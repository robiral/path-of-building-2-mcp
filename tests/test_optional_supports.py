"""Automatic support selection across PoB gem catalog versions."""

import pytest

from conftest import lua_exec
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


@pytest.fixture
def limited_catalog(engine, name):
    engine.call("build_new", className="Sorceress", level=12)
    lua_exec(engine, f'local target = "{name}"\n' + """
        local data = POBMCP.util.build().data
        local original, gems = data.gems, {}
        for id, gem in pairs(original) do
            if gem.name ~= target then
                gems[id] = gem
            elseif target == "Controlled Destruction" then
                gems[id] = setmetatable({ Tier = 0 }, { __index = gem })
            elseif target == "Lightning Attunement" then
                gems[id] = gem
                gems.duplicate = setmetatable({ variantId = "duplicate", id = "duplicate" }, { __index = gem })
            end
        end
        POBMCP.restoreCatalog = function() data.gems = original end
        data.gems = gems
    """)
    try:
        yield engine.call
    finally:
        lua_exec(engine, "POBMCP.restoreCatalog(); POBMCP.restoreCatalog = nil")


@pytest.mark.parametrize(("name", "error"), [
    ("Heavy Projectiles I", "Unknown or untiered"),
    ("Controlled Destruction", "Unknown or untiered"),
    ("Lightning Attunement", "Ambiguous"),
])
def test_optional_supports(limited_catalog, name, error):
    with pytest.raises(PobError, match=f"{error} gem {name}"):
        limited_catalog("gems_apply", skill="Spark", supports=[name], auto=True)
    base = limited_catalog("gems_apply", skill="Spark")
    result = limited_catalog("gems_apply", skill="Spark", auto=True)
    supports = result["groups"][0]["supports"]
    assert supports and name not in supports
    assert result["combinedDPS"] > base["combinedDPS"]
