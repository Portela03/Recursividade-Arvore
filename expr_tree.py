import math

class ExprNode:
    def evaluate(self, env=None):
        raise NotImplementedError

    def derivative(self, var):
        raise NotImplementedError

    def simplify(self):
        return self

    def __str__(self):
        raise NotImplementedError


class Const(ExprNode):
    def __init__(self, value):
        self.value = value

    def evaluate(self, env=None):
        return self.value

    def derivative(self, var):
        return Const(0)

    def simplify(self):
        return self

    def __str__(self):
        return str(self.value)


class Var(ExprNode):
    def __init__(self, name):
        self.name = name

    def evaluate(self, env=None):
        if env and self.name in env:
            return env[self.name]
        raise ValueError(f'Variable {self.name} not provided')

    def derivative(self, var):
        return Const(1) if self.name == var else Const(0)

    def __str__(self):
        return self.name


class Add(ExprNode):
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def evaluate(self, env=None):
        return self.left.evaluate(env) + self.right.evaluate(env)

    def derivative(self, var):
        return Add(self.left.derivative(var), self.right.derivative(var))

    def simplify(self):
        L = self.left.simplify(); R = self.right.simplify()
        if isinstance(L, Const) and isinstance(R, Const):
            return Const(L.value + R.value)
        if isinstance(L, Const) and L.value == 0:
            return R
        if isinstance(R, Const) and R.value == 0:
            return L
        return Add(L, R)

    def __str__(self):
        return f'({self.left} + {self.right})'


class Mul(ExprNode):
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def evaluate(self, env=None):
        return self.left.evaluate(env) * self.right.evaluate(env)

    def derivative(self, var):
        return Add(Mul(self.left.derivative(var), self.right), Mul(self.left, self.right.derivative(var)))

    def simplify(self):
        L = self.left.simplify(); R = self.right.simplify()
        if isinstance(L, Const) and isinstance(R, Const):
            return Const(L.value * R.value)
        if (isinstance(L, Const) and L.value == 0) or (isinstance(R, Const) and R.value == 0):
            return Const(0)
        if isinstance(L, Const) and L.value == 1:
            return R
        if isinstance(R, Const) and R.value == 1:
            return L
        return Mul(L, R)

    def __str__(self):
        return f'({self.left} * {self.right})'


class Pow(ExprNode):
    def __init__(self, base, exp):
        self.base = base
        self.exp = exp

    def evaluate(self, env=None):
        return self.base.evaluate(env) ** self.exp.evaluate(env)

    def derivative(self, var):
        # handle base^const
        if isinstance(self.exp, Const):
            new_exp = Const(self.exp.value - 1)
            return Mul(Mul(Const(self.exp.value), Pow(self.base, new_exp)), self.base.derivative(var))
        raise NotImplementedError('Derivative for general exponent not implemented')

    def simplify(self):
        B = self.base.simplify(); E = self.exp.simplify()
        if isinstance(E, Const) and isinstance(B, Const):
            return Const(B.value ** E.value)
        if isinstance(E, Const) and E.value == 1:
            return B
        if isinstance(E, Const) and E.value == 0:
            return Const(1)
        return Pow(B, E)

    def __str__(self):
        return f'({self.base} ^ {self.exp})'


if __name__ == '__main__':
    x = Var('x')
    expr = Add(Add(Pow(x, Const(2)), Mul(Const(2), x)), Const(1))
    print('expr:', expr)
    print('eval x=3:', expr.evaluate({'x': 3}))
    d = expr.derivative('x')
    print('derivative:', d)
    print('simplified derivative:', d.simplify())
