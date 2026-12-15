"""PoB-PoE2's ``continue`` statement is rewritten to stock-LuaJIT ``goto``."""

from __future__ import annotations

from lupa import luajit21

from pob2_mcp.luasyntax import downlevel


def run(src: str):
    return luajit21.LuaRuntime().execute(downlevel(src.encode()) or src.encode())


def test_continue_in_for_skips_iteration():
    src = "local s = 0 for i = 1, 5 do local x = i if x % 2 == 0 then continue end s = s + x end return s"
    assert run(src) == 9


def test_continue_in_while_and_nested_function():
    src = (
        "local i, s = 0, 0 while i < 4 do i = i + 1 local f = function() for _ = 1, 1 do continue end return 1 end "
        "if i == 2 then continue end s = s + f() end return s"
    )
    assert run(src) == 3


def test_short_lambda_becomes_function():
    src = "local a, b = { x = 1 }, { y = 2 } local t = setmetatable({}, { __index = |_, k| -> a[k] or b[k] }) return t.x + t.y"
    assert run(src) == 3


def test_continue_as_identifier_untouched():
    assert downlevel(b"local t = { continue = 1 } return t.continue") is None
