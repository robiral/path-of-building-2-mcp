from lupa import luajit21

from pob2_mcp.luasyntax import downlevel


def test_const_bindings_preserve_scope_and_multiple_returns():
    src = b"""
    local const = 3
    local obj = {const = 5}
    local function pair() return const, obj.const end
    local a = 9
    do
        const a, -- second binding
            b = pair()
        obj.const = a * 10 + b
    end
    return a, obj.const
    """
    assert luajit21.LuaRuntime().execute(downlevel(src) or src) == (9, 35)


def test_const_with_other_extensions():
    src = b"""
    const twice = |x| -> x * 2
    local sum = 0
    for i = 1, 3 do
        if i == 2 then continue end
        const n = twice(i)
        sum += n
    end
    return sum
    """
    assert luajit21.LuaRuntime().execute(downlevel(src) or src) == 8


def test_only_const_declarations_change():
    src = b"const --[[const a = 2]] x = 'const b = 3' -- continue const c = 4\nreturn x"
    assert downlevel(src) == b"local" + src[5:]
    assert downlevel(b"const x == 1") is None
    assert downlevel(b"const x, = 1") is None


def test_const_identifiers_unchanged():
    assert downlevel(b"local const\nx = 1") is None
    assert downlevel(b"local a = obj.const\nx = 2") is None
    src = b"""
    local const
    const = {const = 1}
    local n = const.const
    n = const
    n = n.const
    return n
    """
    assert downlevel(src) is None
