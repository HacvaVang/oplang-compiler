from utils import ASTGenerator
from src.utils.nodes import *

# ==============================
# 1. Basic class & method (test_001–010)
# ==============================

def test_001():
    source = """
    class A {
        int x;
        void main() {
            x := 1;
            io.writeIntLn(x);
        }
    }
    """
    expected = "Program([ClassDecl(A, [AttributeDecl(PrimitiveType(int), [Attribute(x)]), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[AssignmentStatement(IdLHS(x) := IntLiteral(1)), MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(x))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_002():
    source = """
    class B {
        float a, b := 2.5;
        float sum() {
            return a + b;
        }
    }
    """
    expected = "Program([ClassDecl(B, [AttributeDecl(PrimitiveType(float), [Attribute(a), Attribute(b = FloatLiteral(2.5))]), MethodDecl(PrimitiveType(float) sum([]), BlockStatement(stmts=[ReturnStatement(return BinaryOp(Identifier(a), +, Identifier(b)))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_003():
    source = """
    class C {
        final int N := 10;
        void main() {
            int i := 0;
            for i := 1 to N do
                io.writeIntLn(i);
        }
    }
    """
    expected = "Program([ClassDecl(C, [AttributeDecl(final PrimitiveType(int), [Attribute(N = IntLiteral(10))]), MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(i = IntLiteral(0))])], stmts=[ForStatement(for i := IntLiteral(1) to Identifier(N) do MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(i)))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_004():
    source = """
    class D {
        int[3] arr := {1,2,3};
        int get(int idx) {
            return arr[idx];
        }
    }
    """
    expected = "Program([ClassDecl(D, [AttributeDecl(ArrayType(PrimitiveType(int)[3]), [Attribute(arr = ArrayLiteral({IntLiteral(1), IntLiteral(2), IntLiteral(3)}))]), MethodDecl(PrimitiveType(int) get([Parameter(PrimitiveType(int) idx)]), BlockStatement(stmts=[ReturnStatement(return PostfixExpression(Identifier(arr)[Identifier(idx)]))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_005():
    source = """
    class E extends D {
        int getFirst() {
            return this.arr[0];
        }
    }
    """
    expected = "Program([ClassDecl(E, extends D, [MethodDecl(PrimitiveType(int) getFirst([]), BlockStatement(stmts=[ReturnStatement(return PostfixExpression(ThisExpression(this).arr[IntLiteral(0)]))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_006():
    source = """
    class F {
        string s := "line\\n";
        void main() {
            io.writeStrLn(s);
        }
    }
    """
    expected = "Program([ClassDecl(F, [AttributeDecl(PrimitiveType(string), [Attribute(s = StringLiteral('line\\\\n'))]), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(Identifier(s))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_007():
    source = """
    class G {
        static int counter := 0;
        static void inc() {
            counter := counter + 1;
        }
    }
    """
    expected = "Program([ClassDecl(G, [AttributeDecl(static PrimitiveType(int), [Attribute(counter = IntLiteral(0))]), MethodDecl(static PrimitiveType(void) inc([]), BlockStatement(stmts=[AssignmentStatement(IdLHS(counter) := BinaryOp(Identifier(counter), +, IntLiteral(1)))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_008():
    source = """
    class H {
        H() { }
        H(H other) {
            this := other;
        }
    }
    """
    expected = "Program([ClassDecl(H, [ConstructorDecl(H([]), BlockStatement(stmts=[])), ConstructorDecl(H([Parameter(ClassType(H) other)]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this))) := Identifier(other))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_009():
    source = """
    class I {
        ~I() { io.writeStrLn("bye"); }
    }
    """
    expected = "Program([ClassDecl(I, [DestructorDecl(~I(), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('bye'))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_010():
    source = """
    class J {
        boolean flag := true;
        void test() {
            if flag then
                io.writeStrLn("ok");
            else
                io.writeStrLn("no");
        }
    }
    """
    expected = "Program([ClassDecl(J, [AttributeDecl(PrimitiveType(boolean), [Attribute(flag = BoolLiteral(True))]), MethodDecl(PrimitiveType(void) test([]), BlockStatement(stmts=[IfStatement(if Identifier(flag) then MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('ok')))), else MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('no')))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


# ==============================
# 2. Control Flow (test_011–020)
# ==============================

def test_011():
    source = """
    class K {
        int add(int a; int b) {
            return a + b;
        }
    }
    """
    expected = "Program([ClassDecl(K, [MethodDecl(PrimitiveType(int) add([Parameter(PrimitiveType(int) a), Parameter(PrimitiveType(int) b)]), BlockStatement(stmts=[ReturnStatement(return BinaryOp(Identifier(a), +, Identifier(b)))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_012():
    source = """
    class L {
        void main() {
            int a := 1;
            {
                int a := 2;
                io.writeIntLn(a);
            }
            io.writeIntLn(a);
        }
    }
    """
    expected = "Program([ClassDecl(L, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(a = IntLiteral(1))])], stmts=[BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(a = IntLiteral(2))])], stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(a))))]), MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(a))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_013():
    source = """
    class M {
        int factorial(int n) {
            if n <= 1 then return 1;
            return n * this.factorial(n - 1);
        }
    }
    """
    expected = "Program([ClassDecl(M, [MethodDecl(PrimitiveType(int) factorial([Parameter(PrimitiveType(int) n)]), BlockStatement(stmts=[IfStatement(if BinaryOp(Identifier(n), <=, IntLiteral(1)) then ReturnStatement(return IntLiteral(1))), ReturnStatement(return BinaryOp(Identifier(n), *, PostfixExpression(ThisExpression(this).factorial(BinaryOp(Identifier(n), -, IntLiteral(1))))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_014():
    source = """
    class N {
        void main() {
            int[2] a := {1, 2};
            int[2] b := a;
        }
    }
    """
    expected = "Program([ClassDecl(N, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(ArrayType(PrimitiveType(int)[2]), [Variable(a = ArrayLiteral({IntLiteral(1), IntLiteral(2)}))]), VariableDecl(ArrayType(PrimitiveType(int)[2]), [Variable(b = Identifier(a))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_015():
    source = """
    class O {
        int & getRef(int & x) {
            return x;
        }
    }
    """
    expected = "Program([ClassDecl(O, [MethodDecl(ReferenceType(PrimitiveType(int) &) getRef([Parameter(ReferenceType(PrimitiveType(int) &) x)]), BlockStatement(stmts=[ReturnStatement(return Identifier(x))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_016():
    source = """
    class P {
        void main() {
            int s := 0;
            for i := 1 to 5 do s := s + i;
            io.writeIntLn(s);
        }
    }
    """
    expected = "Program([ClassDecl(P, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(s = IntLiteral(0))])], stmts=[ForStatement(for i := IntLiteral(1) to IntLiteral(5) do AssignmentStatement(IdLHS(s) := BinaryOp(Identifier(s), +, Identifier(i)))), MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(s))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_017():
    source = """
    class Q {
        void main() {
            int x := 5;
            if x == 0 then break;
            x := x - 1;
        }
    }
    """
    expected = "Program([ClassDecl(Q, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(x = IntLiteral(5))])], stmts=[IfStatement(if BinaryOp(Identifier(x), ==, IntLiteral(0)) then BreakStatement()), AssignmentStatement(IdLHS(x) := BinaryOp(Identifier(x), -, IntLiteral(1)))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_018():
    source = """
    class R {
        void main() {
            string s := "He said: \\\"Hi\\\"";
            io.writeStrLn(s);
        }
    }
    """
    expected = "Program([ClassDecl(R, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(string), [Variable(s = StringLiteral('He said: \\\\\"Hi\\\\\"'))])], stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(Identifier(s))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_019():
    source = """
    class S {
        static string greet(string name) {
            return "Hello " ^ name;
        }
    }
    """
    expected = "Program([ClassDecl(S, [MethodDecl(static PrimitiveType(string) greet([Parameter(PrimitiveType(string) name)]), BlockStatement(stmts=[ReturnStatement(return BinaryOp(StringLiteral('Hello '), ^, Identifier(name)))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_020():
    source = """
    class T {
        int bad;
        void main() { }
    }
    """
    expected = "Program([ClassDecl(T, [AttributeDecl(PrimitiveType(int), [Attribute(bad)]), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)

# ======================================
# 3. Expressions & Operations (test_021–030)
# ======================================

def test_021():
    source = """
    class A1 {
        void main() {
            boolean ok := true;
            if !ok then io.writeStrLn("fail");
        }
    }
    """
    expected = "Program([ClassDecl(A1, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(ok = BoolLiteral(True))])], stmts=[IfStatement(if UnaryOp(!, Identifier(ok)) then MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('fail')))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_022():
    source = """
    class A2 {
        void main() {
            int x := 1;
            for i := 1 to 3 do this.update(i);
        }
        void update(int v) { }
    }
    """
    expected = "Program([ClassDecl(A2, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(x = IntLiteral(1))])], stmts=[ForStatement(for i := IntLiteral(1) to IntLiteral(3) do MethodInvocationStatement(PostfixExpression(ThisExpression(this).update(Identifier(i)))))])), MethodDecl(PrimitiveType(void) update([Parameter(PrimitiveType(int) v)]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_023():
    source = """
    class A3 {
        void main() {
            this.run();
        }
        void run() { io.writeStrLn("running"); }
    }
    """
    expected = "Program([ClassDecl(A3, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(ThisExpression(this).run()))])), MethodDecl(PrimitiveType(void) run([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('running'))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_024():
    source = """
    class A4 {
        void main() {
            boolean flag := false;
            if flag then
                io.writeStrLn("false");
                PostfixExpression(Identifier(io).writeStrLn(StringLiteral('false'))
            else
                io.writeStrLn("true");
        }
    }
    """
    expected = "Program([ClassDecl(A4, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(flag = BoolLiteral(False))])], stmts=[IfStatement(if Identifier(flag) then MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('false')))), else MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('true')))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_025():
    source = """
    class A5 {
        void show(int n) { io.writeIntLn(n); }
        void main() {
            this.show(10);
        }
    }
    """
    expected = "Program([ClassDecl(A5, [MethodDecl(PrimitiveType(void) show([Parameter(PrimitiveType(int) n)]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(n))))])), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(ThisExpression(this).show(IntLiteral(10))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_026():
    source = """
    class A6 {
        static void info() { io.writeStrLn("Static call"); }
        void main() {
            A6.info();
        }
    }
    """
    expected = "Program([ClassDecl(A6, [MethodDecl(static PrimitiveType(void) info([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('Static call'))))])), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(A6).info()))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_027():
    source = """
    class A7 {
        void main() {
            int total := 0;
            for i := 1 to 3 do total := total + i;
            io.writeIntLn(total);
        }
    }
    """
    expected = "Program([ClassDecl(A7, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(total = IntLiteral(0))])], stmts=[ForStatement(for i := IntLiteral(1) to IntLiteral(3) do AssignmentStatement(IdLHS(total) := BinaryOp(Identifier(total), +, Identifier(i)))), MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(total))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_028():
    source = """
    class A8 {
        void printMsg(string msg) { io.writeStrLn(msg); }
        void main() {
            this.printMsg("Hello!");
        }
    }
    """
    expected = "Program([ClassDecl(A8, [MethodDecl(PrimitiveType(void) printMsg([Parameter(PrimitiveType(string) msg)]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(Identifier(msg))))])), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(ThisExpression(this).printMsg(StringLiteral('Hello!'))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_029():
    source = """
    class A9 {
        void main() {
            int a := 10;
            int b := 5;
            io.writeIntLn(a - b);
        }
    }
    """
    expected = "Program([ClassDecl(A9, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(a = IntLiteral(10))]), VariableDecl(PrimitiveType(int), [Variable(b = IntLiteral(5))])], stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(a), -, Identifier(b)))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_030():
    source = """
    class A10 {
        void main() {
            int x := 1;
            if x >= 3 then break;
            x := x + 1;
        }
    }
    """
    expected = "Program([ClassDecl(A10, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(x = IntLiteral(1))])], stmts=[IfStatement(if BinaryOp(Identifier(x), >=, IntLiteral(3)) then BreakStatement()), AssignmentStatement(IdLHS(x) := BinaryOp(Identifier(x), +, IntLiteral(1)))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)

# ==============================
# 4. Method calls (test_031–040)
# ==============================

def test_031():
    source = """
    class B1 {
        void main() { this.foo(); }
        void foo() { io.writeStrLn("foo"); }
    }
    """
    expected = "Program([ClassDecl(B1, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(ThisExpression(this).foo()))])), MethodDecl(PrimitiveType(void) foo([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('foo'))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_032():
    source = """
    class B2 {
        void bar(int x) { io.writeIntLn(x); }
        void main() { this.bar(42); }
    }
    """
    expected = "Program([ClassDecl(B2, [MethodDecl(PrimitiveType(void) bar([Parameter(PrimitiveType(int) x)]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(x))))])), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(ThisExpression(this).bar(IntLiteral(42))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_033():
    source = """
    class B3 {
        void greet(string name) { io.writeStrLn("Hello " ^ name); }
        void main() { this.greet("Alice"); }
    }
    """
    expected = "Program([ClassDecl(B3, [MethodDecl(PrimitiveType(void) greet([Parameter(PrimitiveType(string) name)]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(BinaryOp(StringLiteral('Hello '), ^, Identifier(name)))))])), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(ThisExpression(this).greet(StringLiteral('Alice'))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_034():
    source = """
    class B4 {
        static void info() { io.writeStrLn("Static"); }
        void main() { B4.info(); }
    }
    """
    expected = "Program([ClassDecl(B4, [MethodDecl(static PrimitiveType(void) info([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('Static'))))])), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(B4).info()))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_035():
    source = """
    class B5 {
        void main() { this.test(1, 2); }
        void test(int a; int b) { io.writeIntLn(a + b); }
    }
    """
    expected = "Program([ClassDecl(B5, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(ThisExpression(this).test(IntLiteral(1), IntLiteral(2))))])), MethodDecl(PrimitiveType(void) test([Parameter(PrimitiveType(int) a), Parameter(PrimitiveType(int) b)]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(a), +, Identifier(b)))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_036():
    source = """
    class B6 {
        void main() { this.chain().foo(); }
        B6 chain() { return this; }
        void foo() { io.writeStrLn("ok"); }
    }
    """
    expected = "Program([ClassDecl(B6, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(ThisExpression(this).chain().foo()))])), MethodDecl(ClassType(B6) chain([]), BlockStatement(stmts=[ReturnStatement(return ThisExpression(this))])), MethodDecl(PrimitiveType(void) foo([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('ok'))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_037():
    source = """
    class B7 {
        void main() { this.foo().bar(); }
        B7 foo() { return this; }
        void bar() { io.writeStrLn("bar"); }
    }
    """
    expected = "Program([ClassDecl(B7, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(ThisExpression(this).foo().bar()))])), MethodDecl(ClassType(B7) foo([]), BlockStatement(stmts=[ReturnStatement(return ThisExpression(this))])), MethodDecl(PrimitiveType(void) bar([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('bar'))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)

def test_038():
    source = """
    class B8 {
        void main() {
            io.writeIntLn(this.calc(3));
        }
        int calc(int x) {
            return x * x;
        }
    }
    """
    expected = "Program([ClassDecl(B8, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(PostfixExpression(ThisExpression(this).calc(IntLiteral(3))))))])), MethodDecl(PrimitiveType(int) calc([Parameter(PrimitiveType(int) x)]), BlockStatement(stmts=[ReturnStatement(return BinaryOp(Identifier(x), *, Identifier(x)))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)

def test_039():
    source = """
    class B9 {
        void main() { this.printMsg("Hi"); }
        void printMsg(string msg) { io.writeStrLn(msg); }
    }
    """
    expected = "Program([ClassDecl(B9, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(ThisExpression(this).printMsg(StringLiteral('Hi'))))])), MethodDecl(PrimitiveType(void) printMsg([Parameter(PrimitiveType(string) msg)]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(Identifier(msg))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_040():
    source = """
    class B10 {
        void main() { this.add(5, 10); }
        int add(int x; int y) { return x + y; }
    }
    """
    expected = "Program([ClassDecl(B10, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(ThisExpression(this).add(IntLiteral(5), IntLiteral(10))))])), MethodDecl(PrimitiveType(int) add([Parameter(PrimitiveType(int) x), Parameter(PrimitiveType(int) y)]), BlockStatement(stmts=[ReturnStatement(return BinaryOp(Identifier(x), +, Identifier(y)))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


# ==============================
# 5. Array access & misc (test_041–050)
# ==============================

def test_041():
    source = """
    class C1 {
        int[3] arr := {1,2,3};
        void main() { io.writeIntLn(arr[0]); }
    }
    """
    expected = "Program([ClassDecl(C1, [AttributeDecl(ArrayType(PrimitiveType(int)[3]), [Attribute(arr = ArrayLiteral({IntLiteral(1), IntLiteral(2), IntLiteral(3)}))]), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(PostfixExpression(Identifier(arr)[IntLiteral(0)]))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_042():
   source = """
       class C2 {
           int[4] mat := {1,2,3,4};
           void main() {
               io.writeIntLn(mat[2]);
           }
       }
       """
   expected = "Program([ClassDecl(C2, [AttributeDecl(ArrayType(PrimitiveType(int)[4]), [Attribute(mat = ArrayLiteral({IntLiteral(1), IntLiteral(2), IntLiteral(3), IntLiteral(4)}))]), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(PostfixExpression(Identifier(mat)[IntLiteral(2)]))))]))])])"
   assert str(ASTGenerator(source).generate()) == str(expected)

def test_043():
    source = """
    class C3 {
        void main() { int[3] arr := {1,2,3}; io.writeIntLn(arr[2]); }
    }
    """
    expected = "Program([ClassDecl(C3, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(ArrayType(PrimitiveType(int)[3]), [Variable(arr = ArrayLiteral({IntLiteral(1), IntLiteral(2), IntLiteral(3)}))])], stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(PostfixExpression(Identifier(arr)[IntLiteral(2)]))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_044():
    source = """
    class C4 {
        int x := 0;
        void main() { x := x + 1; io.writeIntLn(x); }
    }
    """
    expected = "Program([ClassDecl(C4, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(0))]), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[AssignmentStatement(IdLHS(x) := BinaryOp(Identifier(x), +, IntLiteral(1))), MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(x))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_045():
    source = """
    class C5 {
        void main() { string s := "hello"; io.writeStrLn(s); }
    }
    """
    expected = "Program([ClassDecl(C5, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(string), [Variable(s = StringLiteral('hello'))])], stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(Identifier(s))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_046():
    source = """
    class C6 {
        int a := 5, b := 10;
        void main() { io.writeIntLn(a * b); }
    }
    """
    expected = "Program([ClassDecl(C6, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(5)), Attribute(b = IntLiteral(10))]), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(a), *, Identifier(b)))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_047():
    source = """
    class C7 {
        void main() { int x := 3; int y := 4; io.writeIntLn(x + y); }
    }
    """
    expected = "Program([ClassDecl(C7, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(x = IntLiteral(3))]), VariableDecl(PrimitiveType(int), [Variable(y = IntLiteral(4))])], stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(x), +, Identifier(y)))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_048():
    source = """
        class C8 {
            int[4] nums := {1,2,3,4};
            void main() {
                io.writeIntLn(nums[3]);
            }
        }
        """
    expected = "Program([ClassDecl(C8, [AttributeDecl(ArrayType(PrimitiveType(int)[4]), [Attribute(nums = ArrayLiteral({IntLiteral(1), IntLiteral(2), IntLiteral(3), IntLiteral(4)}))]), MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(PostfixExpression(Identifier(nums)[IntLiteral(3)]))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)

def test_049():
    source = """
    class C9 {
        void main() { boolean flag := true; if flag then io.writeStrLn("yes"); }
    }
    """
    expected = "Program([ClassDecl(C9, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(flag = BoolLiteral(True))])], stmts=[IfStatement(if Identifier(flag) then MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('yes')))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_050():
    source = """
    class C10 {
        void main() {
            int x := 1;
            if x > 0 then
                x := x * 2;
            io.writeIntLn(x);
        }
    }
    """
    expected = "Program([ClassDecl(C10, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(x = IntLiteral(1))])], stmts=[IfStatement(if BinaryOp(Identifier(x), >, IntLiteral(0)) then AssignmentStatement(IdLHS(x) := BinaryOp(Identifier(x), *, IntLiteral(2)))), MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(x))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)

# ==============================
# 6. Inheritance & Overriding (test_051–060)
# ==============================

def test_051():
    source = """
    class A { void foo() { io.writeStrLn("A"); } }
    class B extends A { void foo() { io.writeStrLn("B"); } }
    """
    expected = "Program([ClassDecl(A, [MethodDecl(PrimitiveType(void) foo([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('A'))))]))]), ClassDecl(B, extends A, [MethodDecl(PrimitiveType(void) foo([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('B'))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_052():
    source = """
    class Base { int x := 1; }
    class Derived extends Base { void show() { io.writeIntLn(x); } }
    """
    expected = "Program([ClassDecl(Base, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(1))])]), ClassDecl(Derived, extends Base, [MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(x))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_053():
    source = """
    class A {
        void print() { io.writeStrLn("A"); }
    }
    class B extends A {
        void print() {
            super.print();
            io.writeStrLn("B");
        }
    }
    """
    expected = "Program([ClassDecl(A, [MethodDecl(PrimitiveType(void) print([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('A'))))]))]), ClassDecl(B, extends A, [MethodDecl(PrimitiveType(void) print([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(super).print())), MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('B'))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_054():
    source = """
    class X { int a := 10; }
    class Y extends X { int b := 20; }
    """
    expected = "Program([ClassDecl(X, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(10))])]), ClassDecl(Y, extends X, [AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(20))])])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_055():
    source = """
    class C1 { void f() { } }
    class C2 extends C1 { void f(int x) { io.writeIntLn(x); } }
    """
    expected = "Program([ClassDecl(C1, [MethodDecl(PrimitiveType(void) f([]), BlockStatement(stmts=[]))]), ClassDecl(C2, extends C1, [MethodDecl(PrimitiveType(void) f([Parameter(PrimitiveType(int) x)]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(x))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)

def test_056():
    source = """
    class Parent {
        int val := 5;
    }
    class Child extends Parent {
        void show() { io.writeIntLn(val + 1); }
    }
    """
    expected = "Program([ClassDecl(Parent, [AttributeDecl(PrimitiveType(int), [Attribute(val = IntLiteral(5))])]), ClassDecl(Child, extends Parent, [MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(val), +, IntLiteral(1)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_057():
    source = """
    class A {
        int x := 1;
    }
    class B extends A {
        int y := 2;
        void sum() { io.writeIntLn(x + y); }
    }
    """
    expected = "Program([ClassDecl(A, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(1))])]), ClassDecl(B, extends A, [AttributeDecl(PrimitiveType(int), [Attribute(y = IntLiteral(2))]), MethodDecl(PrimitiveType(void) sum([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(x), +, Identifier(y)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_058():
    source = """
    class A {
        void show() { io.writeStrLn("A"); }
    }

    class B extends A {
        void show() {
            io.writeStrLn("B");
            super.show();
        }
    }
    """
    expected = "Program([ClassDecl(A, [MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('A'))))]))]), ClassDecl(B, extends A, [MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('B')))), MethodInvocationStatement(PostfixExpression(Identifier(super).show()))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_059():
    source = """
    class Base { int x := 10; }
    class Derived extends Base { void inc() { x := x + 1; } }
    """
    expected = "Program([ClassDecl(Base, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(10))])]), ClassDecl(Derived, extends Base, [MethodDecl(PrimitiveType(void) inc([]), BlockStatement(stmts=[AssignmentStatement(IdLHS(x) := BinaryOp(Identifier(x), +, IntLiteral(1)))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_060():
    source = """
    class A { int a := 1; }
    class B extends A { int b := 2; }
    class C extends B {
        int c := 3;
        void show() { io.writeIntLn(a + b + c); }
    }
    """
    expected = "Program([ClassDecl(A, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(1))])]), ClassDecl(B, extends A, [AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(2))])]), ClassDecl(C, extends B, [AttributeDecl(PrimitiveType(int), [Attribute(c = IntLiteral(3))]), MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(a), +, Identifier(b)), +, Identifier(c)))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)

# ==============================
# 7. More inheritance & overriding (test_061–070)
# ==============================

def test_061():
    source = """
    class A { void f() { io.writeStrLn("A"); } }
    class B extends A { void f() { super.f(); io.writeStrLn("B"); } }
    """
    expected = "Program([ClassDecl(A, [MethodDecl(PrimitiveType(void) f([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('A'))))]))]), ClassDecl(B, extends A, [MethodDecl(PrimitiveType(void) f([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(super).f())), MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('B'))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_062():
    source = """
    class Parent { int val := 5; }
    class Child extends Parent { void show() { io.writeIntLn(val * 2); } }
    """
    expected = "Program([ClassDecl(Parent, [AttributeDecl(PrimitiveType(int), [Attribute(val = IntLiteral(5))])]), ClassDecl(Child, extends Parent, [MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(val), *, IntLiteral(2)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_063():
    source = """
    class X { void a() { io.writeStrLn("X"); } }
    class Y extends X { void a() { io.writeStrLn("Y"); } }
    class Z extends Y { void a() { super.a(); io.writeStrLn("Z"); } }
    """
    expected = "Program([ClassDecl(X, [MethodDecl(PrimitiveType(void) a([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('X'))))]))]), ClassDecl(Y, extends X, [MethodDecl(PrimitiveType(void) a([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('Y'))))]))]), ClassDecl(Z, extends Y, [MethodDecl(PrimitiveType(void) a([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(super).a())), MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('Z'))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_064():
    source = """
    class Base { int x := 1; }
    class Derived extends Base { int y := 2; }
    class MoreDerived extends Derived {
        void show() { io.writeIntLn(x + y); }
    }
    """
    expected = "Program([ClassDecl(Base, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(1))])]), ClassDecl(Derived, extends Base, [AttributeDecl(PrimitiveType(int), [Attribute(y = IntLiteral(2))])]), ClassDecl(MoreDerived, extends Derived, [MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(x), +, Identifier(y)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_065():
    source = """
    class A { int a := 1; }
    class B extends A { int b := 2; }
    class C extends B { int c := 3; }
    class D extends C {
        void sum() { io.writeIntLn(a + b + c); }
    }
    """
    expected = "Program([ClassDecl(A, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(1))])]), ClassDecl(B, extends A, [AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(2))])]), ClassDecl(C, extends B, [AttributeDecl(PrimitiveType(int), [Attribute(c = IntLiteral(3))])]), ClassDecl(D, extends C, [MethodDecl(PrimitiveType(void) sum([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(a), +, Identifier(b)), +, Identifier(c)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_066():
    source = """
    class Alpha { void foo() { io.writeStrLn("Alpha"); } }
    class Beta extends Alpha { void foo() { super.foo(); io.writeStrLn("Beta"); } }
    class Gamma extends Beta { void foo() { super.foo(); io.writeStrLn("Gamma"); } }
    """
    expected = "Program([ClassDecl(Alpha, [MethodDecl(PrimitiveType(void) foo([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('Alpha'))))]))]), ClassDecl(Beta, extends Alpha, [MethodDecl(PrimitiveType(void) foo([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(super).foo())), MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('Beta'))))]))]), ClassDecl(Gamma, extends Beta, [MethodDecl(PrimitiveType(void) foo([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(super).foo())), MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('Gamma'))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_067():
    source = """
    class Parent { int x := 1; int y := 2; }
    class Child extends Parent { void show() { io.writeIntLn(x * y); } }
    """
    expected = "Program([ClassDecl(Parent, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(1))]), AttributeDecl(PrimitiveType(int), [Attribute(y = IntLiteral(2))])]), ClassDecl(Child, extends Parent, [MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(x), *, Identifier(y)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_068():
    source = """
    class A { void show() { io.writeStrLn("A"); } }
    class B extends A { void show() { io.writeStrLn("B"); super.show(); } }
    class C extends B { void show() { super.show(); io.writeStrLn("C"); } }
    """
    expected = "Program([ClassDecl(A, [MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('A'))))]))]), ClassDecl(B, extends A, [MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('B')))), MethodInvocationStatement(PostfixExpression(Identifier(super).show()))]))]), ClassDecl(C, extends B, [MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(super).show())), MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('C'))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_069():
    source = """
    class Base { int val := 1; }
    class Derived extends Base { void inc() { val := val + 1; } }
    class SubDerived extends Derived { void doubleInc() { this.inc(); this.inc(); } }
    """
    expected = "Program([ClassDecl(Base, [AttributeDecl(PrimitiveType(int), [Attribute(val = IntLiteral(1))])]), ClassDecl(Derived, extends Base, [MethodDecl(PrimitiveType(void) inc([]), BlockStatement(stmts=[AssignmentStatement(IdLHS(val) := BinaryOp(Identifier(val), +, IntLiteral(1)))]))]), ClassDecl(SubDerived, extends Derived, [MethodDecl(PrimitiveType(void) doubleInc([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(ThisExpression(this).inc())), MethodInvocationStatement(PostfixExpression(ThisExpression(this).inc()))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_070():
    source = """
    class Parent { int a := 1; int b := 2; }
    class Child extends Parent { int c := 3;
        void sum() { io.writeIntLn(a + b + c); }
    }
    """
    expected = "Program([ClassDecl(Parent, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(1))]), AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(2))])]), ClassDecl(Child, extends Parent, [AttributeDecl(PrimitiveType(int), [Attribute(c = IntLiteral(3))]), MethodDecl(PrimitiveType(void) sum([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(a), +, Identifier(b)), +, Identifier(c)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected
def test_071():
    source = """
    class X { int p := 5; int q := 10; }
    class Y extends X { void display() { io.writeIntLn(p - q); } }
    """
    expected = "Program([ClassDecl(X, [AttributeDecl(PrimitiveType(int), [Attribute(p = IntLiteral(5))]), AttributeDecl(PrimitiveType(int), [Attribute(q = IntLiteral(10))])]), ClassDecl(Y, extends X, [MethodDecl(PrimitiveType(void) display([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(p), -, Identifier(q)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_072():
    source = """
    class Alpha { int m := 7; int n := 3; }
    class Beta extends Alpha { int o := 2;
        void compute() { io.writeIntLn(m * n * o); }
    }
    """
    expected = "Program([ClassDecl(Alpha, [AttributeDecl(PrimitiveType(int), [Attribute(m = IntLiteral(7))]), AttributeDecl(PrimitiveType(int), [Attribute(n = IntLiteral(3))])]), ClassDecl(Beta, extends Alpha, [AttributeDecl(PrimitiveType(int), [Attribute(o = IntLiteral(2))]), MethodDecl(PrimitiveType(void) compute([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(m), *, Identifier(n)), *, Identifier(o)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_073():
    source = """
    class Foo { int a := 1; int b := 2; }
    class Bar extends Foo { int c := 3; int d := 4;
        void total() { io.writeIntLn(a + b + c + d); }
    }
    """
    expected = "Program([ClassDecl(Foo, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(1))]), AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(2))])]), ClassDecl(Bar, extends Foo, [AttributeDecl(PrimitiveType(int), [Attribute(c = IntLiteral(3))]), AttributeDecl(PrimitiveType(int), [Attribute(d = IntLiteral(4))]), MethodDecl(PrimitiveType(void) total([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(BinaryOp(Identifier(a), +, Identifier(b)), +, Identifier(c)), +, Identifier(d)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_074():
    source = """
    class Base { int x := 10; }
    class Derived extends Base { int y := 20; void sum() { io.writeIntLn(x + y); } }
    """
    expected = "Program([ClassDecl(Base, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(10))])]), ClassDecl(Derived, extends Base, [AttributeDecl(PrimitiveType(int), [Attribute(y = IntLiteral(20))]), MethodDecl(PrimitiveType(void) sum([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(x), +, Identifier(y)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_075():
    source = """
    class Node { int val := 1; int next := 0; }
    class LinkedList extends Node { void printSum() { io.writeIntLn(val + next); } }
    """
    expected = "Program([ClassDecl(Node, [AttributeDecl(PrimitiveType(int), [Attribute(val = IntLiteral(1))]), AttributeDecl(PrimitiveType(int), [Attribute(next = IntLiteral(0))])]), ClassDecl(LinkedList, extends Node, [MethodDecl(PrimitiveType(void) printSum([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(val), +, Identifier(next)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_076():
    source = """
    class Point { int x := 0; int y := 0; }
    class Point3D extends Point { int z := 0; void print() { io.writeIntLn(x + y + z); } }
    """
    expected = "Program([ClassDecl(Point, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(0))]), AttributeDecl(PrimitiveType(int), [Attribute(y = IntLiteral(0))])]), ClassDecl(Point3D, extends Point, [AttributeDecl(PrimitiveType(int), [Attribute(z = IntLiteral(0))]), MethodDecl(PrimitiveType(void) print([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(x), +, Identifier(y)), +, Identifier(z)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_077():
    source = """
    class Animal { int age := 5; }
    class Dog extends Animal { int weight := 10; void show() { io.writeIntLn(age * weight); } }
    """
    expected = "Program([ClassDecl(Animal, [AttributeDecl(PrimitiveType(int), [Attribute(age = IntLiteral(5))])]), ClassDecl(Dog, extends Animal, [AttributeDecl(PrimitiveType(int), [Attribute(weight = IntLiteral(10))]), MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(age), *, Identifier(weight)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_078():
    source = """
    class A { int a := 1; }
    class B extends A { int b := 2; }
    class C extends B { void total() { io.writeIntLn(a + b); } }
    """
    expected = "Program([ClassDecl(A, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(1))])]), ClassDecl(B, extends A, [AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(2))])]), ClassDecl(C, extends B, [MethodDecl(PrimitiveType(void) total([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(a), +, Identifier(b)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_079():
    source = """
    class Shape { int width := 5; int height := 10; }
    class Rectangle extends Shape { void area() { io.writeIntLn(width * height); } }
    """
    expected = "Program([ClassDecl(Shape, [AttributeDecl(PrimitiveType(int), [Attribute(width = IntLiteral(5))]), AttributeDecl(PrimitiveType(int), [Attribute(height = IntLiteral(10))])]), ClassDecl(Rectangle, extends Shape, [MethodDecl(PrimitiveType(void) area([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(width), *, Identifier(height)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_080():
    source = """
    class Alpha { int a := 1; int b := 2; }
    class Beta extends Alpha { int c := 3; void sum() { io.writeIntLn(a + b + c); } }
    """
    expected = "Program([ClassDecl(Alpha, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(1))]), AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(2))])]), ClassDecl(Beta, extends Alpha, [AttributeDecl(PrimitiveType(int), [Attribute(c = IntLiteral(3))]), MethodDecl(PrimitiveType(void) sum([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(a), +, Identifier(b)), +, Identifier(c)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_081():
    source = """
    class X { int x := 1; }
    class Y extends X { int y := 2; void show() { io.writeIntLn(x + y); } }
    class Z extends Y { int z := 3; void total() { io.writeIntLn(x + y + z); } }
    """
    expected = "Program([ClassDecl(X, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(1))])]), ClassDecl(Y, extends X, [AttributeDecl(PrimitiveType(int), [Attribute(y = IntLiteral(2))]), MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(x), +, Identifier(y)))))]))]), ClassDecl(Z, extends Y, [AttributeDecl(PrimitiveType(int), [Attribute(z = IntLiteral(3))]), MethodDecl(PrimitiveType(void) total([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(x), +, Identifier(y)), +, Identifier(z)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_082():
    source = """
    class M { int m1 := 1; int m2 := 2; }
    class N extends M { void sum() { io.writeIntLn(m1 + m2); } }
    """
    expected = "Program([ClassDecl(M, [AttributeDecl(PrimitiveType(int), [Attribute(m1 = IntLiteral(1))]), AttributeDecl(PrimitiveType(int), [Attribute(m2 = IntLiteral(2))])]), ClassDecl(N, extends M, [MethodDecl(PrimitiveType(void) sum([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(m1), +, Identifier(m2)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_083():
    source = """
    class Parent { int a := 1; }
    class Child1 extends Parent { int b := 2; }
    class Child2 extends Parent { int c := 3; void show() { io.writeIntLn(a + c); } }
    """
    expected = "Program([ClassDecl(Parent, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(1))])]), ClassDecl(Child1, extends Parent, [AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(2))])]), ClassDecl(Child2, extends Parent, [AttributeDecl(PrimitiveType(int), [Attribute(c = IntLiteral(3))]), MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(a), +, Identifier(c)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_084():
    source = """
    class Alpha { int a := 1; int b := 2; }
    class Beta extends Alpha { int c := 3; int d := 4; void sum() { io.writeIntLn(a + b + c + d); } }
    """
    expected = "Program([ClassDecl(Alpha, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(1))]), AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(2))])]), ClassDecl(Beta, extends Alpha, [AttributeDecl(PrimitiveType(int), [Attribute(c = IntLiteral(3))]), AttributeDecl(PrimitiveType(int), [Attribute(d = IntLiteral(4))]), MethodDecl(PrimitiveType(void) sum([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(BinaryOp(Identifier(a), +, Identifier(b)), +, Identifier(c)), +, Identifier(d)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_085():
    source = """
    class A { int a := 1; }
    class B extends A { int b := 2; void show() { io.writeIntLn(a + b); } }
    class C extends B { void print() { io.writeIntLn(a + b); } }
    """
    expected = "Program([ClassDecl(A, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(1))])]), ClassDecl(B, extends A, [AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(2))]), MethodDecl(PrimitiveType(void) show([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(a), +, Identifier(b)))))]))]), ClassDecl(C, extends B, [MethodDecl(PrimitiveType(void) print([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(a), +, Identifier(b)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_086():
    source = """
    class Shape { int width := 5; int height := 10; }
    class Circle extends Shape { int radius := 7; void area() { io.writeIntLn(width * height * radius); } }
    """
    expected = "Program([ClassDecl(Shape, [AttributeDecl(PrimitiveType(int), [Attribute(width = IntLiteral(5))]), AttributeDecl(PrimitiveType(int), [Attribute(height = IntLiteral(10))])]), ClassDecl(Circle, extends Shape, [AttributeDecl(PrimitiveType(int), [Attribute(radius = IntLiteral(7))]), MethodDecl(PrimitiveType(void) area([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(width), *, Identifier(height)), *, Identifier(radius)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_087():
    source = """
    class Base { int x := 1; int y := 2; }
    class Derived extends Base { void multiply() { io.writeIntLn(x * y); } void add() { io.writeIntLn(x + y); } }
    """
    expected = "Program([ClassDecl(Base, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(1))]), AttributeDecl(PrimitiveType(int), [Attribute(y = IntLiteral(2))])]), ClassDecl(Derived, extends Base, [MethodDecl(PrimitiveType(void) multiply([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(x), *, Identifier(y)))))])), MethodDecl(PrimitiveType(void) add([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(x), +, Identifier(y)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_088():
    source = """
    class Parent { int a := 1; }
    class Child extends Parent { int b := 2; void sum() { io.writeIntLn(a + b); } void diff() { io.writeIntLn(a - b); } }
    """
    expected = "Program([ClassDecl(Parent, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(1))])]), ClassDecl(Child, extends Parent, [AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(2))]), MethodDecl(PrimitiveType(void) sum([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(a), +, Identifier(b)))))])), MethodDecl(PrimitiveType(void) diff([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(a), -, Identifier(b)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_089():
    source = """
    class Alpha { int a := 1; }
    class Beta extends Alpha { int b := 2; }
    class Gamma extends Beta { int c := 3; void print() { io.writeIntLn(a + b + c); } }
    """
    expected = "Program([ClassDecl(Alpha, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(1))])]), ClassDecl(Beta, extends Alpha, [AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(2))])]), ClassDecl(Gamma, extends Beta, [AttributeDecl(PrimitiveType(int), [Attribute(c = IntLiteral(3))]), MethodDecl(PrimitiveType(void) print([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(a), +, Identifier(b)), +, Identifier(c)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_090():
    source = """
    class Parent { int x := 1; int y := 2; int z := 3; }
    class Child extends Parent { void compute() { io.writeIntLn(x + y + z); } }
    """
    expected = "Program([ClassDecl(Parent, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(1))]), AttributeDecl(PrimitiveType(int), [Attribute(y = IntLiteral(2))]), AttributeDecl(PrimitiveType(int), [Attribute(z = IntLiteral(3))])]), ClassDecl(Child, extends Parent, [MethodDecl(PrimitiveType(void) compute([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(x), +, Identifier(y)), +, Identifier(z)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_091():
    source = """
    class Foo { int a := 1; int b := 2; int c := 3; }
    class Bar extends Foo { void total() { io.writeIntLn(a + b + c); } }
    """
    expected = "Program([ClassDecl(Foo, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(1))]), AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(2))]), AttributeDecl(PrimitiveType(int), [Attribute(c = IntLiteral(3))])]), ClassDecl(Bar, extends Foo, [MethodDecl(PrimitiveType(void) total([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(a), +, Identifier(b)), +, Identifier(c)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_092():
    source = """
    class Base { int x := 5; int y := 10; }
    class Child extends Base { void multiply() { io.writeIntLn(x * y); } }
    """
    expected = "Program([ClassDecl(Base, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(5))]), AttributeDecl(PrimitiveType(int), [Attribute(y = IntLiteral(10))])]), ClassDecl(Child, extends Base, [MethodDecl(PrimitiveType(void) multiply([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(x), *, Identifier(y)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_093():
    source = """
    class Point { int x := 3; int y := 4; }
    class Distance extends Point { void squareSum() { io.writeIntLn(x * x + y * y); } }
    """
    expected = "Program([ClassDecl(Point, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(3))]), AttributeDecl(PrimitiveType(int), [Attribute(y = IntLiteral(4))])]), ClassDecl(Distance, extends Point, [MethodDecl(PrimitiveType(void) squareSum([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(x), *, Identifier(x)), +, BinaryOp(Identifier(y), *, Identifier(y))))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_094():
    source = """
    class Rectangle { int width := 2; int height := 3; }
    class Area extends Rectangle { void compute() { io.writeIntLn(width * height); } }
    """
    expected = "Program([ClassDecl(Rectangle, [AttributeDecl(PrimitiveType(int), [Attribute(width = IntLiteral(2))]), AttributeDecl(PrimitiveType(int), [Attribute(height = IntLiteral(3))])]), ClassDecl(Area, extends Rectangle, [MethodDecl(PrimitiveType(void) compute([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(width), *, Identifier(height)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_095():
    source = """
    class Circle { int radius := 5; }
    class Area extends Circle { void compute() { io.writeIntLn(radius * radius * 3); } }
    """
    expected = "Program([ClassDecl(Circle, [AttributeDecl(PrimitiveType(int), [Attribute(radius = IntLiteral(5))])]), ClassDecl(Area, extends Circle, [MethodDecl(PrimitiveType(void) compute([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(radius), *, Identifier(radius)), *, IntLiteral(3)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_096():
    source = """
    class Alpha { int p := 1; int q := 2; }
    class Beta extends Alpha { void sum() { io.writeIntLn(p + q); } }
    """
    expected = "Program([ClassDecl(Alpha, [AttributeDecl(PrimitiveType(int), [Attribute(p = IntLiteral(1))]), AttributeDecl(PrimitiveType(int), [Attribute(q = IntLiteral(2))])]), ClassDecl(Beta, extends Alpha, [MethodDecl(PrimitiveType(void) sum([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(p), +, Identifier(q)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_097():
    source = """
    class Parent { int a := 2; int b := 3; }
    class Child extends Parent { void product() { io.writeIntLn(a * b); } }
    """
    expected = "Program([ClassDecl(Parent, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(2))]), AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(3))])]), ClassDecl(Child, extends Parent, [MethodDecl(PrimitiveType(void) product([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(a), *, Identifier(b)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_098():
    source = """
    class Numbers { int x := 1; int y := 2; int z := 3; }
    class Sum extends Numbers { void total() { io.writeIntLn(x + y + z); } }
    """
    expected = "Program([ClassDecl(Numbers, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(1))]), AttributeDecl(PrimitiveType(int), [Attribute(y = IntLiteral(2))]), AttributeDecl(PrimitiveType(int), [Attribute(z = IntLiteral(3))])]), ClassDecl(Sum, extends Numbers, [MethodDecl(PrimitiveType(void) total([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(x), +, Identifier(y)), +, Identifier(z)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_099():
    source = """
    class A { int a := 1; }
    class B extends A { int b := 2; void sum() { io.writeIntLn(a + b); } }
    """
    expected = "Program([ClassDecl(A, [AttributeDecl(PrimitiveType(int), [Attribute(a = IntLiteral(1))])]), ClassDecl(B, extends A, [AttributeDecl(PrimitiveType(int), [Attribute(b = IntLiteral(2))]), MethodDecl(PrimitiveType(void) sum([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(Identifier(a), +, Identifier(b)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_100():
    source = """
    class Base { int x := 1; int y := 2; }
    class Derived extends Base { int z := 3; void compute() { io.writeIntLn(x + y + z); } }
    """
    expected = "Program([ClassDecl(Base, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(1))]), AttributeDecl(PrimitiveType(int), [Attribute(y = IntLiteral(2))])]), ClassDecl(Derived, extends Base, [AttributeDecl(PrimitiveType(int), [Attribute(z = IntLiteral(3))]), MethodDecl(PrimitiveType(void) compute([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(BinaryOp(BinaryOp(Identifier(x), +, Identifier(y)), +, Identifier(z)))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_101():
    """Test comprehensive program with multiple classes and features"""
    source = """class BaseClass {
        static int count := 0;
        final string name;

        BaseClass(string & name) {
            this.name := name;
            BaseClass.count := BaseClass.count + 1;
        }

        ~BaseClass() {
            BaseClass.count := BaseClass.count - 1;
        }

        static int getCount() {
            return BaseClass.count;
        }

        string getName() {
            return this.name;
        }
    }

    class DerivedClass extends BaseClass {
        int[5] data;

        DerivedClass(string & name) {
            this.data := {1, 2, 3, 4, 5};
        }

        int & getDataRef(int index) {
            return this.data[index];
        }

        void processData() {
            for i := 0 to 4 do {
                this.data[i] := this.data[i] * 2;
            }
        }
    }"""
    expected="Program([ClassDecl(BaseClass, [AttributeDecl(static PrimitiveType(int), [Attribute(count = IntLiteral(0))]), AttributeDecl(final PrimitiveType(string), [Attribute(name)]), ConstructorDecl(BaseClass([Parameter(ReferenceType(PrimitiveType(string) &) name)]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).name)) := Identifier(name)), AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(BaseClass).count)) := BinaryOp(PostfixExpression(Identifier(BaseClass).count), +, IntLiteral(1)))])), DestructorDecl(~BaseClass(), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(BaseClass).count)) := BinaryOp(PostfixExpression(Identifier(BaseClass).count), -, IntLiteral(1)))])), MethodDecl(static PrimitiveType(int) getCount([]), BlockStatement(stmts=[ReturnStatement(return PostfixExpression(Identifier(BaseClass).count))])), MethodDecl(PrimitiveType(string) getName([]), BlockStatement(stmts=[ReturnStatement(return PostfixExpression(ThisExpression(this).name))]))]), ClassDecl(DerivedClass, extends BaseClass, [AttributeDecl(ArrayType(PrimitiveType(int)[5]), [Attribute(data)]), ConstructorDecl(DerivedClass([Parameter(ReferenceType(PrimitiveType(string) &) name)]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).data)) := ArrayLiteral({IntLiteral(1), IntLiteral(2), IntLiteral(3), IntLiteral(4), IntLiteral(5)}))])), MethodDecl(ReferenceType(PrimitiveType(int) &) getDataRef([Parameter(PrimitiveType(int) index)]), BlockStatement(stmts=[ReturnStatement(return PostfixExpression(ThisExpression(this).data[Identifier(index)]))])), MethodDecl(PrimitiveType(void) processData([]), BlockStatement(stmts=[ForStatement(for i := IntLiteral(0) to IntLiteral(4) do BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).data[Identifier(i)])) := BinaryOp(PostfixExpression(ThisExpression(this).data[Identifier(i)]), *, IntLiteral(2)))]))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_102():
    source = """
    class V {
        void foo() {
            a := 1;
            a[2 + 3] := 2;
            a.b.c[3] := 3;
            this.a := 4;
            this.a[2] := 5;
        }
    }
    """
    expected = Program([
            ClassDecl("V", None, [
                MethodDecl(
                    False, PrimitiveType("void"), "foo", [],
                    BlockStatement([], [
                        AssignmentStatement(
                            IdLHS("a"),
                            IntLiteral(1)
                        ),
                        AssignmentStatement(
                            PostfixLHS(
                                PostfixExpression(
                                    Identifier("a"),
                                    [ArrayAccess(
                                        BinaryOp(IntLiteral(2), "+", IntLiteral(3))
                                    )]
                                )
                            ),
                            IntLiteral(2)
                        ),
                        AssignmentStatement(
                            PostfixLHS(
                                PostfixExpression(
                                    Identifier("a"),
                                    [MemberAccess("b"), MemberAccess("c"), ArrayAccess(IntLiteral(3))]
                                )
                            ),
                            IntLiteral(3)
                        ),
                        AssignmentStatement(
                            PostfixLHS(
                                PostfixExpression(
                                    ThisExpression(),
                                    [MemberAccess("a")]
                                )
                            ),
                            IntLiteral(4)
                        ),
                        AssignmentStatement(
                            PostfixLHS(
                                PostfixExpression(
                                    ThisExpression(),
                                    [MemberAccess("a"), ArrayAccess(IntLiteral(2))]
                                )
                            ),
                            IntLiteral(5)
                        )
                    ])
                )
            ])
        ])
    assert str(ASTGenerator(source).generate()) == str(expected)

def test_103():
    source = """
    class Example1 {
        int factorial(int n){
            if n == 0 then return 1; else return n * this.factorial(n - 1);
        }

        void main(){
            int x;
            x := io.readInt();
            io.writeIntLn(this.factorial(x));
        }
    }
    """
    expected = 'Program([ClassDecl(Example1, [MethodDecl(PrimitiveType(int) factorial([Parameter(PrimitiveType(int) n)]), BlockStatement(stmts=[IfStatement(if BinaryOp(Identifier(n), ==, IntLiteral(0)) then ReturnStatement(return IntLiteral(1)), else ReturnStatement(return BinaryOp(Identifier(n), *, PostfixExpression(ThisExpression(this).factorial(BinaryOp(Identifier(n), -, IntLiteral(1)))))))])), MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(x)])], stmts=[AssignmentStatement(IdLHS(x) := PostfixExpression(Identifier(io).readInt())), MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(PostfixExpression(ThisExpression(this).factorial(Identifier(x))))))]))])])'
    assert str(ASTGenerator(source).generate()) == str(expected)


def test_104():
    source = """
    class MathUtils {
        static void swap(int & a; int & b) {
            int temp := a;
            a := b;
            b := temp;
        }

        static void modifyArray(int[5] & arr; int index; int value) {
            arr[index] := value;
        }

        static int & findMax(int[5] & arr) {
            int & max := arr[0];
            for i := 1 to 4 do {
                if (arr[i] > max) then {
                    max := arr[i];
                }
            }
            return max;
        }
    }

    class StringBuilder {
        string & content := a;
        StringBuilder(string & content) {
            this.content := content;
        }

        StringBuilder & append(string & text) {
            this.content := this.content ^ text;
            return this;
        }

        StringBuilder & appendLine(string & text) {
            this.content := this.content ^ text ^ "n";
            return this;
        }

        string & toString() {
            return this.content;
        }
    }

    class Example4 {
        void main() {
            ## Reference variables
            int x := 10, y := 20;
            int & xRef := x;
            int & yRef := y;
            int[5] numbers := {1, 2, 3, 4, 5};
            int & maxRef := MathUtils.findMax(numbers);
            string text := "Hello";
            StringBuilder & builder := new StringBuilder(text);

            io.writeIntLn(xRef);  ## 10
            io.writeIntLn(yRef);  ## 20

            ## Pass by reference
            MathUtils.swap(x, y);
            io.writeIntLn(x);  ## 20
            io.writeIntLn(y);  ## 10

            ## Array references
            MathUtils.modifyArray(numbers, 2, 99);
            io.writeIntLn(numbers[2]);  ## 99

            ## Reference return
            maxRef := 100;
            io.writeIntLn(numbers[2]);  ## 100

            ## Method chaining with references
            builder.append(" ").append("World").appendLine("!");
            io.writeStrLn(builder.toString());  ## "Hello World!"
        }
    }
    """
    expected = "Program([ClassDecl(MathUtils, [MethodDecl(static PrimitiveType(void) swap([Parameter(ReferenceType(PrimitiveType(int) &) a), Parameter(ReferenceType(PrimitiveType(int) &) b)]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(temp = Identifier(a))])], stmts=[AssignmentStatement(IdLHS(a) := Identifier(b)), AssignmentStatement(IdLHS(b) := Identifier(temp))])), MethodDecl(static PrimitiveType(void) modifyArray([Parameter(ReferenceType(ArrayType(PrimitiveType(int)[5]) &) arr), Parameter(PrimitiveType(int) index), Parameter(PrimitiveType(int) value)]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(arr)[Identifier(index)])) := Identifier(value))])), MethodDecl(static ReferenceType(PrimitiveType(int) &) findMax([Parameter(ReferenceType(ArrayType(PrimitiveType(int)[5]) &) arr)]), BlockStatement(vars=[VariableDecl(ReferenceType(PrimitiveType(int) &), [Variable(max = PostfixExpression(Identifier(arr)[IntLiteral(0)]))])], stmts=[ForStatement(for i := IntLiteral(1) to IntLiteral(4) do BlockStatement(stmts=[IfStatement(if ParenthesizedExpression((BinaryOp(PostfixExpression(Identifier(arr)[Identifier(i)]), >, Identifier(max)))) then BlockStatement(stmts=[AssignmentStatement(IdLHS(max) := PostfixExpression(Identifier(arr)[Identifier(i)]))]))])), ReturnStatement(return Identifier(max))]))]), ClassDecl(StringBuilder, [AttributeDecl(ReferenceType(PrimitiveType(string) &), [Attribute(content = Identifier(a))]), ConstructorDecl(StringBuilder([Parameter(ReferenceType(PrimitiveType(string) &) content)]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).content)) := Identifier(content))])), MethodDecl(ReferenceType(ClassType(StringBuilder) &) append([Parameter(ReferenceType(PrimitiveType(string) &) text)]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).content)) := BinaryOp(PostfixExpression(ThisExpression(this).content), ^, Identifier(text))), ReturnStatement(return ThisExpression(this))])), MethodDecl(ReferenceType(ClassType(StringBuilder) &) appendLine([Parameter(ReferenceType(PrimitiveType(string) &) text)]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).content)) := BinaryOp(BinaryOp(PostfixExpression(ThisExpression(this).content), ^, Identifier(text)), ^, StringLiteral('n'))), ReturnStatement(return ThisExpression(this))])), MethodDecl(ReferenceType(PrimitiveType(string) &) toString([]), BlockStatement(stmts=[ReturnStatement(return PostfixExpression(ThisExpression(this).content))]))]), ClassDecl(Example4, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(x = IntLiteral(10)), Variable(y = IntLiteral(20))]), VariableDecl(ReferenceType(PrimitiveType(int) &), [Variable(xRef = Identifier(x))]), VariableDecl(ReferenceType(PrimitiveType(int) &), [Variable(yRef = Identifier(y))]), VariableDecl(ArrayType(PrimitiveType(int)[5]), [Variable(numbers = ArrayLiteral({IntLiteral(1), IntLiteral(2), IntLiteral(3), IntLiteral(4), IntLiteral(5)}))]), VariableDecl(ReferenceType(PrimitiveType(int) &), [Variable(maxRef = PostfixExpression(Identifier(MathUtils).findMax(Identifier(numbers))))]), VariableDecl(PrimitiveType(string), [Variable(text = StringLiteral('Hello'))]), VariableDecl(ReferenceType(ClassType(StringBuilder) &), [Variable(builder = ObjectCreation(new StringBuilder(Identifier(text))))])], stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(xRef)))), MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(yRef)))), MethodInvocationStatement(PostfixExpression(Identifier(MathUtils).swap(Identifier(x), Identifier(y)))), MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(x)))), MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(Identifier(y)))), MethodInvocationStatement(PostfixExpression(Identifier(MathUtils).modifyArray(Identifier(numbers), IntLiteral(2), IntLiteral(99)))), MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(PostfixExpression(Identifier(numbers)[IntLiteral(2)])))), AssignmentStatement(IdLHS(maxRef) := IntLiteral(100)), MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(PostfixExpression(Identifier(numbers)[IntLiteral(2)])))), MethodInvocationStatement(PostfixExpression(Identifier(builder).append(StringLiteral(' ')).append(StringLiteral('World')).appendLine(StringLiteral('!')))), MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(PostfixExpression(Identifier(builder).toString()))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)

def test_105():
    source = """
    class Rectangle {
        float length, width;
        static int count;

        ## Default constructor
        Rectangle() {
            this.length := 1.0;
            this.width := 1.0;
            Rectangle.count := Rectangle.count + 1;
        }

        ## Copy constructor
        Rectangle(Rectangle other) {
            this.length := other.length;
            this.width := other.width;
            Rectangle.count := Rectangle.count + 1;
        }

        ## User-defined constructor
        Rectangle(float length, width) {
            this.length := length;
            this.width := width;
            Rectangle.count := Rectangle.count + 1;
        }

        ## Destructor
        ~Rectangle() {
            Rectangle.count := Rectangle.count - 1;
            io.writeStrLn("Rectangle destroyed");
        }

        float getArea() {
            return this.length * this.width;
        }

        static int getCount() {
            return Rectangle.count;
        }
    }

    class Example3 {
        void main() {
            ## Using different constructors
            Rectangle r1 := new Rectangle();           ## Default constructor
            Rectangle r2 := new Rectangle(5.0, 3.0);  ## User-defined constructor
            Rectangle r3 := new Rectangle(r2);        ## Copy constructor

            io.writeFloatLn(r1.getArea());  ## 1.0
            io.writeFloatLn(r2.getArea());  ## 15.0
            io.writeFloatLn(r3.getArea());  ## 15.0
            io.writeIntLn(Rectangle.getCount());  ## 3

            ## Destructors will be called automatically when objects go out of scope
        }
    }
    """
    expected = "Program([ClassDecl(Rectangle, [AttributeDecl(PrimitiveType(float), [Attribute(length), Attribute(width)]), AttributeDecl(static PrimitiveType(int), [Attribute(count)]), ConstructorDecl(Rectangle([]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).length)) := FloatLiteral(1.0)), AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).width)) := FloatLiteral(1.0)), AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(Rectangle).count)) := BinaryOp(PostfixExpression(Identifier(Rectangle).count), +, IntLiteral(1)))])), ConstructorDecl(Rectangle([Parameter(ClassType(Rectangle) other)]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).length)) := PostfixExpression(Identifier(other).length)), AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).width)) := PostfixExpression(Identifier(other).width)), AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(Rectangle).count)) := BinaryOp(PostfixExpression(Identifier(Rectangle).count), +, IntLiteral(1)))])), ConstructorDecl(Rectangle([Parameter(PrimitiveType(float) length), Parameter(PrimitiveType(float) width)]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).length)) := Identifier(length)), AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).width)) := Identifier(width)), AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(Rectangle).count)) := BinaryOp(PostfixExpression(Identifier(Rectangle).count), +, IntLiteral(1)))])), DestructorDecl(~Rectangle(), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(Rectangle).count)) := BinaryOp(PostfixExpression(Identifier(Rectangle).count), -, IntLiteral(1))), MethodInvocationStatement(PostfixExpression(Identifier(io).writeStrLn(StringLiteral('Rectangle destroyed'))))])), MethodDecl(PrimitiveType(float) getArea([]), BlockStatement(stmts=[ReturnStatement(return BinaryOp(PostfixExpression(ThisExpression(this).length), *, PostfixExpression(ThisExpression(this).width)))])), MethodDecl(static PrimitiveType(int) getCount([]), BlockStatement(stmts=[ReturnStatement(return PostfixExpression(Identifier(Rectangle).count))]))]), ClassDecl(Example3, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(ClassType(Rectangle), [Variable(r1 = ObjectCreation(new Rectangle()))]), VariableDecl(ClassType(Rectangle), [Variable(r2 = ObjectCreation(new Rectangle(FloatLiteral(5.0), FloatLiteral(3.0))))]), VariableDecl(ClassType(Rectangle), [Variable(r3 = ObjectCreation(new Rectangle(Identifier(r2))))])], stmts=[MethodInvocationStatement(PostfixExpression(Identifier(io).writeFloatLn(PostfixExpression(Identifier(r1).getArea())))), MethodInvocationStatement(PostfixExpression(Identifier(io).writeFloatLn(PostfixExpression(Identifier(r2).getArea())))), MethodInvocationStatement(PostfixExpression(Identifier(io).writeFloatLn(PostfixExpression(Identifier(r3).getArea())))), MethodInvocationStatement(PostfixExpression(Identifier(io).writeIntLn(PostfixExpression(Identifier(Rectangle).getCount()))))]))])])"
    assert str(ASTGenerator(source).generate()) == str(expected)
def test_106():
    """Test mixed declarations in class"""
    source = """class TestClass {
        int x;
        TestClass() {
            return something;
        }
        void method() {
            return something;
        }
        ~TestClass() {
            return something;
        }
    }"""
