"""
Test cases for OPLang code generation.
This file contains test cases for the code generator.
Students should add more test cases here.
"""

from src.utils.nodes import *
from utils import CodeGenerator

def test_001():
    """int literal"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(
                            Identifier("io"),
                            [MethodCall("writeInt", [IntLiteral(10)])]
                        )
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "10"


def test_002():
    """float literal"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(
                            Identifier("io"),
                            [MethodCall("writeFloat", [FloatLiteral(3.5)])]
                        )
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "3.5"

def test_003():
    """boolean true"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(
                            Identifier("io"),
                            [MethodCall("writeBool", [IntLiteral(1)])]
                        )
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "true"


def test_004():
    """boolean false"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(
                            Identifier("io"),
                            [MethodCall("writeBool", [IntLiteral(0)])]
                        )
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "false"


def test_005():
    """string literal"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(
                            Identifier("io"),
                            [MethodCall("writeStr", [StringLiteral("hello")])]
                        )
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "hello"


def test_006():
    """empty string"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(
                            Identifier("io"),
                            [MethodCall("writeStr", [StringLiteral("")])]
                        )
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == ""


def test_007():
    """int array literal"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(
                        False,
                        ArrayType(PrimitiveType("int"), 2),
                        [Variable("a", ArrayLiteral([IntLiteral(1), IntLiteral(2)]))]
                    )],
                    [
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("io"),
                                [MethodCall("writeInt", [
                                    PostfixExpression(
                                        Identifier("a"),
                                        [ArrayAccess(IntLiteral(0))]
                                    )
                                ])]
                            )
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "1"


def test_008():
    """float array literal"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(
                        False,
                        ArrayType(PrimitiveType("float"), 2),
                        [Variable("a", ArrayLiteral([FloatLiteral(1.5), FloatLiteral(2.5)]))]
                    )],
                    [
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("io"),
                                [MethodCall("writeFloat", [
                                    PostfixExpression(
                                        Identifier("a"),
                                        [ArrayAccess(IntLiteral(1))]
                                    )
                                ])]
                            )
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "2.5"

def test_009():
    """nil literal"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(
                        False,
                        ClassType("Main"),
                        [Variable("x", NilLiteral())]
                    )],
                    []
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == ""

def test_010():
    """array literal + access"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(
                            Identifier("io"),
                            [MethodCall("writeInt", [
                                PostfixExpression(
                                    ArrayLiteral([IntLiteral(5), IntLiteral(6)]),
                                    [ArrayAccess(IntLiteral(1))]
                                )
                            ])]
                        )
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "6"

def test_011():
    """int variable declaration and assignment"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(
                        False,
                        PrimitiveType("int"),
                        [Variable("a", IntLiteral(5))]
                    )],
                    [
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("io"),
                                [MethodCall("writeInt", [Identifier("a")])]
                            )
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "5"

def test_012():
    """int variable declaration with initialization"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(
                True,
                PrimitiveType("void"),
                "main",
                [],
                BlockStatement(
                    [
                        VariableDecl(
                            False,
                            PrimitiveType("int"),
                            [Variable("a", IntLiteral(10))]
                        )
                    ],
                    [
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("io"),
                                [MethodCall("writeInt", [Identifier("a")])]
                            )
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "10"

def test_013():
    """binary expression in variable initialization"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(
                True,
                PrimitiveType("void"),
                "main",
                [],
                BlockStatement(
                    [
                        VariableDecl(
                            False,
                            PrimitiveType("int"),
                            [Variable(
                                "a",
                                BinaryOp(
                                    IntLiteral(2),
                                    "+",
                                    BinaryOp(
                                        IntLiteral(3),
                                        "*",
                                        IntLiteral(4)
                                    )
                                )
                            )]
                        )
                    ],
                    [
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("io"),
                                [MethodCall("writeInt", [Identifier("a")])]
                            )
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "14"



def test_014():
    """float variable declaration"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(
                        False,
                        PrimitiveType("float"),
                        [Variable("f", FloatLiteral(2.5))]
                    )],
                    [
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("io"),
                                [MethodCall("writeFloat", [Identifier("f")])]
                            )
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "2.5"

def test_015():
    """simple assignment"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(
                True,
                PrimitiveType("void"),
                "main",
                [],
                BlockStatement(
                    [
                        VariableDecl(
                            False,
                            PrimitiveType("int"),
                            [Variable("a")]
                        )
                    ],
                    [
                        AssignmentStatement(
                            IdLHS("a"),
                            IntLiteral(7)
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("io"),
                                [MethodCall("writeInt", [Identifier("a")])]
                            )
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "7"


def test_016():
    """assignment with binary expression"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(
                True,
                PrimitiveType("void"),
                "main",
                [],
                BlockStatement(
                    [
                        VariableDecl(
                            False,
                            PrimitiveType("int"),
                            [Variable("a")]
                        )
                    ],
                    [
                        AssignmentStatement(
                            IdLHS("a"),
                            BinaryOp(
                                IntLiteral(10),
                                "-",
                                IntLiteral(3)
                            )
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("io"),
                                [MethodCall("writeInt", [Identifier("a")])]
                            )
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "7"


def test_017():
    """self assignment"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(
                True,
                PrimitiveType("void"),
                "main",
                [],
                BlockStatement(
                    [
                        VariableDecl(
                            False,
                            PrimitiveType("int"),
                            [Variable("a", IntLiteral(5))]
                        )
                    ],
                    [
                        AssignmentStatement(
                            IdLHS("a"),
                            BinaryOp(
                                Identifier("a"),
                                "+",
                                IntLiteral(1)
                            )
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("io"),
                                [MethodCall("writeInt", [Identifier("a")])]
                            )
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "6"


def test_018():
    """array element assignment"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(
                True,
                PrimitiveType("void"),
                "main",
                [],
                BlockStatement(
                    [
                        VariableDecl(
                            False,
                            ArrayType(PrimitiveType("int"), 2),
                            [Variable("a", ArrayLiteral([IntLiteral(1), IntLiteral(2)]))]
                        )
                    ],
                    [
                        AssignmentStatement(
                            PostfixLHS(
                                PostfixExpression(
                                    Identifier("a"),
                                    [ArrayAccess(IntLiteral(1))]
                                )
                            ),
                            IntLiteral(10)
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("io"),
                                [MethodCall("writeInt", [
                                    PostfixExpression(
                                        Identifier("a"),
                                        [ArrayAccess(IntLiteral(1))]
                                    )
                                ])]
                            )
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "10"


def test_019():
    """multiple assignments"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(
                True,
                PrimitiveType("void"),
                "main",
                [],
                BlockStatement(
                    [
                        VariableDecl(
                            False,
                            PrimitiveType("int"),
                            [Variable("a")]
                        ),
                        VariableDecl(
                            False,
                            PrimitiveType("int"),
                            [Variable("b")]
                        )
                    ],
                    [
                        AssignmentStatement(IdLHS("a"), IntLiteral(3)),
                        AssignmentStatement(IdLHS("b"), IntLiteral(4)),
                        AssignmentStatement(
                            IdLHS("a"),
                            BinaryOp(
                                Identifier("a"),
                                "*",
                                Identifier("b")
                            )
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("io"),
                                [MethodCall("writeInt", [Identifier("a")])]
                            )
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "12"


def test_020():
    """nested binary expression assignment"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(
                True,
                PrimitiveType("void"),
                "main",
                [],
                BlockStatement(
                    [
                        VariableDecl(
                            False,
                            PrimitiveType("int"),
                            [Variable("a")]
                        )
                    ],
                    [
                        AssignmentStatement(
                            IdLHS("a"),
                            BinaryOp(
                                BinaryOp(
                                    IntLiteral(2),
                                    "+",
                                    IntLiteral(3)
                                ),
                                "*",
                                IntLiteral(4)
                            )
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("io"),
                                [MethodCall("writeInt", [Identifier("a")])]
                            )
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "20"

# Tiếp tục từ test_020...

def test_021():
    """Toán tử chia nguyên (int div) và lấy dư (mod) [cite: 1, 96, 97]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [BinaryOp(IntLiteral(10), "\\", IntLiteral(3))])
                        ])
                    ),
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [BinaryOp(IntLiteral(10), "%", IntLiteral(4))])
                        ])
                    )
                ])
            )
        ])
    ])
    # 10 \ 3 = 3; 10 % 4 = 2
    assert CodeGenerator().generate_and_run(ast) == "32"


def test_022():
    """Toán tử Unary Minus (-) và Unary Plus (+) [cite: 1, 91, 92, 118]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [UnaryOp("-", IntLiteral(5))])
                        ])
                    ),
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [UnaryOp("+", IntLiteral(10))])
                        ])
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "-510"


def test_023():
    """Thứ tự ưu tiên: Nhân (*) trước Cộng (+) [cite: 1, 112, 114]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [
                                BinaryOp(IntLiteral(2), "+", BinaryOp(IntLiteral(3), "*", IntLiteral(4)))
                            ])
                        ])
                    )
                ])
            )
        ])
    ])
    # 2 + 3 * 4 = 14
    assert CodeGenerator().generate_and_run(ast) == "14"


def test_024():
    """Sử dụng ParenthesizedExpression để thay đổi độ ưu tiên [cite: 1, 78, 105]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [
                                BinaryOp(ParenthesizedExpression(BinaryOp(IntLiteral(2), "+", IntLiteral(3))), "*", IntLiteral(4))
                            ])
                        ])
                    )
                ])
            )
        ])
    ])
    # (2 + 3) * 4 = 20
    assert CodeGenerator().generate_and_run(ast) == "20"


def test_025():
    """Toán tử lũy thừa hoặc nối chuỗi (Caret ^) [cite: 1, 29, 115]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeStr", [BinaryOp(StringLiteral("OP"), "^", StringLiteral("Lang"))])
                        ])
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "OPLang"


def test_026():
    """Phép chia số thực (float div) [cite: 1, 24, 114]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeFloat", [BinaryOp(FloatLiteral(5.0), "/", FloatLiteral(2.0))])
                        ])
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "2.5"


def test_027():
    """Toán tử so sánh bằng (==) và khác (!=) [cite: 1, 25, 108]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeBool", [BinaryOp(IntLiteral(5), "==", IntLiteral(5))])
                        ])
                    ),
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeBool", [BinaryOp(IntLiteral(5), "!=", IntLiteral(3))])
                        ])
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "truetrue"


def test_028():
    """Toán tử so sánh quan hệ (>, <, >=, <=) [cite: 1, 25, 106]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeBool", [BinaryOp(IntLiteral(10), ">=", IntLiteral(10))])
                        ])
                    ),
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeBool", [BinaryOp(IntLiteral(3), "<", IntLiteral(5))])
                        ])
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "truetrue"


def test_029():
    """Toán tử logic AND (&&) [cite: 1, 26, 110]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeBool", [BinaryOp(BoolLiteral(True), "&&", BoolLiteral(False))])
                        ])
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "false"


def test_030():
    """Toán tử logic OR (||) [cite: 1, 26, 110]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeBool", [BinaryOp(BoolLiteral(True), "||", BoolLiteral(False))])
                        ])
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "true"


def test_031():
    """Toán tử Unary NOT (!) [cite: 1, 27, 117]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeBool", [UnaryOp("!", BoolLiteral(True))])
                        ])
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "false"


def test_032():
    """Kết hợp so sánh và logic phức tạp [cite: 1, 106, 110]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeBool", [
                                BinaryOp(
                                    BinaryOp(IntLiteral(5), ">", IntLiteral(3)),
                                    "&&",
                                    BinaryOp(IntLiteral(10), "==", IntLiteral(10))
                                )
                            ])
                        ])
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "true"


def test_033():
    """Biểu thức toán tử Unary lồng nhau [cite: 1, 118]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [UnaryOp("-", UnaryOp("-", IntLiteral(10)))])
                        ])
                    )
                ])
            )
        ])
    ])
    # -(-10) = 10
    assert CodeGenerator().generate_and_run(ast) == "10"


def test_034():
    """Toán tử NOT lồng nhau trên Boolean [cite: 1, 117]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeBool", [UnaryOp("!", UnaryOp("!", BoolLiteral(True)))])
                        ])
                    )
                ])
            )
        ])
    ])
    # !!true = true
    assert CodeGenerator().generate_and_run(ast) == "true"


def test_035():
    """Toán tử Unary NOT (!) trên biểu thức phức hợp"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeBool", [
                                UnaryOp("!", ParenthesizedExpression(BinaryOp(IntLiteral(1), "==", IntLiteral(1))))
                            ])
                        ])
                    )
                ])
            )
        ])
    ])
    # !(1 == 1) -> false
    assert CodeGenerator().generate_and_run(ast) == "false"


def test_036():
    """Khai báo nhiều biến trong một dòng [cite: 135, 55]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [
                        Variable("a", IntLiteral(1)),
                        Variable("b", IntLiteral(2)),
                        Variable("c", IntLiteral(3))
                    ])],
                    [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("a")])])
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("b")])])
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("c")])])
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "123"


def test_037():
    """Khai báo biến hằng (FINAL) [cite: 1, 17, 66]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(True, PrimitiveType("int"), [Variable("X", IntLiteral(100))])],
                    [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("X")])])
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "100"


def test_038():
    """Gán giá trị biểu thức phức tạp cho biến [cite: 1, 129]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("res")])],
                    [
                        AssignmentStatement(IdLHS("res"), BinaryOp(IntLiteral(10), "+", BinaryOp(IntLiteral(20), "*", IntLiteral(2)))),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("res")])])
                        )
                    ]
                )
            )
        ])
    ])
    # 10 + 20 * 2 = 50
    assert CodeGenerator().generate_and_run(ast) == "50"


def test_039():
    """Toán tử so sánh trên Float [cite: 1, 41, 104]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeBool", [BinaryOp(FloatLiteral(1.5), "<=", FloatLiteral(1.5))])
                        ])
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "true"


def test_040():
    """Sử dụng thuộc tính static của lớp (Static Member Access) [cite: 1, 16, 68]"""
    ast = Program([
        ClassDecl("MathUtils", None, [
            AttributeDecl(True, False, PrimitiveType("int"), [Attribute("PI_APPROX", IntLiteral(3))])
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("MathUtils"), [MemberAccess("PI_APPROX")])])
                        ])
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "3"

# --- NHÓM CẤU TRÚC ĐIỀU KHIỂN: IF & FOR (041 - 060) ---

def test_041():
    """If-Then đơn giản (điều kiện đúng)"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    IfStatement(
                        BinaryOp(IntLiteral(1), "==", IntLiteral(1)),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeStr", [StringLiteral("true")])])),
                        None
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "true"

def test_042():
    """If-Then-Else (điều kiện sai)"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    IfStatement(
                        BinaryOp(IntLiteral(1), "==", IntLiteral(0)),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeStr", [StringLiteral("if")])])),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeStr", [StringLiteral("else")])]))
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "else"

def test_043():
    """Vòng lặp For To (tăng dần)"""
    # for i := 1 to 3 do io.writeInt(i)
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("i")])],
                    [ForStatement(
                        "i", IntLiteral(1), "to", IntLiteral(3),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("i")])]))
                    )]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "123"

def test_044():
    """Vòng lặp For Downto (giảm dần)"""
    # for i := 3 downto 1 do io.writeInt(i)
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("i")])],
                    [ForStatement(
                        "i", IntLiteral(3), "downto", IntLiteral(1),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("i")])]))
                    )]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "321"

def test_045():
    """Vòng lặp For với BlockStatement bên trong"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("i")])],
                    [ForStatement(
                        "i", IntLiteral(1), "to", IntLiteral(2),
                        BlockStatement([], [
                            MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeStr", [StringLiteral("A")])])),
                            MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("i")])]))
                        ])
                    )]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "A1A2"

def test_046():
    """Câu lệnh Break trong vòng lặp For"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("i")])],
                    [ForStatement(
                        "i", IntLiteral(1), "to", IntLiteral(10),
                        BlockStatement([], [
                            IfStatement(BinaryOp(Identifier("i"), "==", IntLiteral(3)), BreakStatement(), None),
                            MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("i")])]))
                        ])
                    )]
                )
            )
        ])
    ])
    # Chỉ in 1 và 2, đến 3 thì break
    assert CodeGenerator().generate_and_run(ast) == "12"

def test_047():
    """Câu lệnh Continue trong vòng lặp For"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("i")])],
                    [ForStatement(
                        "i", IntLiteral(1), "to", IntLiteral(4),
                        BlockStatement([], [
                            IfStatement(BinaryOp(Identifier("i"), "==", IntLiteral(2)), ContinueStatement(), None),
                            MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("i")])]))
                        ])
                    )]
                )
            )
        ])
    ])
    # Bỏ qua giá trị 2 -> kết quả 134
    assert CodeGenerator().generate_and_run(ast) == "134"

def test_048():
    """Vòng lặp For lồng nhau (Nested For)"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("i"), Variable("j")])],
                    [ForStatement(
                        "i", IntLiteral(1), "to", IntLiteral(2),
                        ForStatement(
                            "j", IntLiteral(1), "to", IntLiteral(2),
                            MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("j")])]))
                        )
                    )]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "1212"

def test_049():
    """If lồng nhau (Nested If)"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    IfStatement(
                        BinaryOp(IntLiteral(10), ">", IntLiteral(5)),
                        IfStatement(
                            BinaryOp(IntLiteral(1), "==", IntLiteral(1)),
                            MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeStr", [StringLiteral("Nested")])])),
                            None
                        ),
                        None
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "Nested"

def test_050():
    """For với giới hạn là biểu thức phức tạp"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("i")])],
                    [ForStatement(
                        "i", BinaryOp(IntLiteral(1), "+", IntLiteral(1)), "to", BinaryOp(IntLiteral(2), "*", IntLiteral(2)),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("i")])]))
                    )]
                )
            )
        ])
    ])
    # Từ 2 đến 4
    assert CodeGenerator().generate_and_run(ast) == "234"

def test_051():
    """
    Kiểm tra ReturnStatement ngắt luồng thực thi (Early Return).
    Phương thức test() sẽ thoát ngay khi gặp return, không in số 99.
    """
    ast = Program([
        ClassDecl("Main", None, [
            # Phương thức phụ trả về int
            MethodDecl(True, PrimitiveType("int"), "test", [],
                BlockStatement([], [
                    ReturnStatement(IntLiteral(1)),
                    # Lệnh này không bao giờ được chạy
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [IntLiteral(99)])
                        ])
                    )
                ])
            ),
            # Phương thức main (Trong AST vẫn để trả về int để khớp Parser)
            # CodeGenerator cần map cái này thành public static void main(String[] args)
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(
                        PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [
                                PostfixExpression(Identifier("Main"), [MethodCall("test", [])])
                            ])
                        ])
                    )
                ])
            )
        ])
    ])
    # Kết quả mong đợi trên console là "1"
    assert CodeGenerator().generate_and_run(ast) == "1"

def test_052():
    """Return giá trị từ phương thức int"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("int"), "getValue", [],
                BlockStatement([], [ReturnStatement(IntLiteral(42))])
            ),
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [PostfixExpression(Identifier("Main"), [MethodCall("getValue", [])])])
                    ]))
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "42"

def test_053():
    """Vòng lặp For To không chạy nếu start > end"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("i")])],
                    [ForStatement(
                        "i", IntLiteral(10), "to", IntLiteral(5),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("i")])]))
                    )]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == ""

def test_054():
    """Vòng lặp For Downto không chạy nếu start < end"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("i")])],
                    [ForStatement(
                        "i", IntLiteral(5), "downto", IntLiteral(10),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("i")])]))
                    )]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == ""

def test_055():
    """Tính tổng bằng vòng lặp For"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("i"), Variable("sum", IntLiteral(0))])],
                    [
                        ForStatement("i", IntLiteral(1), "to", IntLiteral(5),
                            AssignmentStatement(IdLHS("sum"), BinaryOp(Identifier("sum"), "+", Identifier("i")))
                        ),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("sum")])]))
                    ]
                )
            )
        ])
    ])
    # 1+2+3+4+5 = 15
    assert CodeGenerator().generate_and_run(ast) == "15"

def test_056():
    """If với nhiều điều kiện kết hợp (&&, ||)"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    IfStatement(
                        BinaryOp(BinaryOp(IntLiteral(1), "<", IntLiteral(2)), "&&", BinaryOp(IntLiteral(3), ">", IntLiteral(1))),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeStr", [StringLiteral("ok")])])),
                        None
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "ok"

def test_057():
    """Dangling Else - Kiểm tra Else thuộc về If gần nhất"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    IfStatement(
                        BinaryOp(IntLiteral(1), "==", IntLiteral(1)),
                        IfStatement(
                            BinaryOp(IntLiteral(1), "==", IntLiteral(0)),
                            MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeStr", [StringLiteral("inner")])])),
                            MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeStr", [StringLiteral("else_inner")])]))
                        ),
                        None
                    )
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "else_inner"

def test_058():
    """For loop với biến điều khiển được cập nhật trong thân vòng lặp (Side effect)"""
    # Lưu ý: Ngữ pháp OPLang thường không cho phép thay đổi biến scalarvar trực tiếp,
    # nhưng ở mức AST ta vẫn test khả năng sinh mã.
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("i")])],
                    [ForStatement(
                        "i", IntLiteral(1), "to", IntLiteral(3),
                        BlockStatement([], [
                            MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("i")])])),
                            AssignmentStatement(IdLHS("i"), BinaryOp(Identifier("i"), "+", IntLiteral(0))) # Gán lại chính nó
                        ])
                    )]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "123"

def test_059():
    """Vòng lặp For 1 lần duy nhất"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("i")])],
                    [ForStatement("i", IntLiteral(5), "to", IntLiteral(5),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("i")])]))
                    )]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "5"

def test_060():
    """Vòng lặp lồng If và Break"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("i")])],
                    [ForStatement("i", IntLiteral(1), "to", IntLiteral(5),
                        BlockStatement([], [
                            IfStatement(BinaryOp(Identifier("i"), "==", IntLiteral(2)), BreakStatement(), None),
                            MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("i")])]))
                        ])
                    )]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "1"
def test_061():
    """Gọi phương thức tĩnh từ lớp Utils (U > M)"""
    ast = Program([
        ClassDecl("Utils", None, [
            MethodDecl(True, PrimitiveType("int"), "add",
                [Parameter(PrimitiveType("int"), "a"), Parameter(PrimitiveType("int"), "b")],
                BlockStatement([], [ReturnStatement(BinaryOp(Identifier("a"), "+", Identifier("b")))])
            )
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [
                            PostfixExpression(Identifier("Utils"), [
                                MethodCall("add", [IntLiteral(30), IntLiteral(31)])
                            ])
                        ])
                    ]))
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "61"

def test_062():
    """Truy cập và gán thuộc tính instance lớp SubData (S > M)"""
    ast = Program([
        ClassDecl("SubData", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("val", IntLiteral(10))])
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("SubData"), [Variable("s", ObjectCreation("SubData", []))])],
                    [
                        AssignmentStatement(
                            PostfixLHS(PostfixExpression(Identifier("s"), [MemberAccess("val")])),
                            IntLiteral(62)
                        ),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("s"), [MemberAccess("val")])])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "62"

def test_063():
    """Sử dụng ThisExpression để gọi phương thức nội bộ lớp Worker (W > M)"""
    ast = Program([
        ClassDecl("Worker", None, [
            MethodDecl(False, PrimitiveType("int"), "getVal", [], BlockStatement([], [ReturnStatement(IntLiteral(63))])),
            MethodDecl(False, PrimitiveType("void"), "run", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [PostfixExpression(ThisExpression(), [MethodCall("getVal", [])])])
                    ]))
                ]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("Worker"), [Variable("w", ObjectCreation("Worker", []))])],
                    [MethodInvocationStatement(PostfixExpression(Identifier("w"), [MethodCall("run", [])]))]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "63"

def test_064():
    """Chaining phức tạp: Tĩnh -> Phương thức -> Thuộc tính (Utils.getObj().id)"""
    ast = Program([
        ClassDecl("Utils", None, [
            MethodDecl(True, ClassType("SubData"), "getObj", [],
                BlockStatement([], [ReturnStatement(ObjectCreation("SubData", []))]))
        ]),
        ClassDecl("SubData", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("id", IntLiteral(64))])
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [
                            PostfixExpression(Identifier("Utils"), [
                                MethodCall("getObj", []),
                                MemberAccess("id")
                            ])
                        ])
                    ]))
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "64"

def test_065():
    """Phương thức trả về float và ép kiểu ngầm định khi in"""
    ast = Program([
        ClassDecl("Utils", None, [
            MethodDecl(True, PrimitiveType("float"), "getPi", [],
                BlockStatement([], [ReturnStatement(FloatLiteral(3.14))]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeFloat", [PostfixExpression(Identifier("Utils"), [MethodCall("getPi", [])])])
                    ]))
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "3.14"

def test_066():
    """Kiểm tra Local Variable Scope trong Method"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, PrimitiveType("int"), [Variable("x", IntLiteral(66))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("x")])]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "66"

def test_067():
    """Cập nhật thuộc tính qua phương thức (Setter-like)"""
    ast = Program([
        ClassDecl("SubData", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("score", IntLiteral(0))]),
            MethodDecl(False, PrimitiveType("void"), "setScore", [Parameter(PrimitiveType("int"), "s")],
                BlockStatement([], [
                    AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(), [MemberAccess("score")])), Identifier("s"))
                ]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("SubData"), [Variable("sd", ObjectCreation("SubData", []))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("sd"), [MethodCall("setScore", [IntLiteral(67)])])),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("sd"), [MemberAccess("score")])])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "67"

def test_068():
    """Sử dụng Constructor để khởi tạo thuộc tính"""
    ast = Program([
        ClassDecl("SubData", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("val")]),
            ConstructorDecl("SubData", [Parameter(PrimitiveType("int"), "v")],
                BlockStatement([], [
                    AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(), [MemberAccess("val")])), Identifier("v"))
                ]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("SubData"), [Variable("s", ObjectCreation("SubData", [IntLiteral(68)]))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("s"), [MemberAccess("val")])])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "68"

def test_069():
    """Tham số là Object: Truyền đối tượng vào phương thức tĩnh"""
    ast = Program([
        ClassDecl("SubData", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("val", IntLiteral(69))])
        ]),
        ClassDecl("Utils", None, [
            MethodDecl(True, PrimitiveType("void"), "printVal", [Parameter(ClassType("SubData"), "obj")],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [PostfixExpression(Identifier("obj"), [MemberAccess("val")])])
                    ]))
                ]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("SubData"), [Variable("s", ObjectCreation("SubData", []))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("Utils"), [MethodCall("printVal", [Identifier("s")])]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "69"

def test_070():
    """Kết hợp toán tử BinaryOp với Member Access"""
    ast = Program([
        ClassDecl("SubData", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("x", IntLiteral(35))]),
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("y", IntLiteral(35))])
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("SubData"), [Variable("s", ObjectCreation("SubData", []))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [
                                BinaryOp(
                                    PostfixExpression(Identifier("s"), [MemberAccess("x")]),
                                    "+",
                                    PostfixExpression(Identifier("s"), [MemberAccess("y")])
                                )
                            ])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "70"

def test_071():
    """Truy cập mảng và tính toán: arr[0] + arr[1]"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ArrayType(PrimitiveType("int"), 2), [Variable("arr", ArrayLiteral([IntLiteral(40), IntLiteral(31)]))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [
                                BinaryOp(
                                    PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(0))]),
                                    "+",
                                    PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(1))])
                                )
                            ])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "71"

def test_072():
    """Gán giá trị vào mảng qua PostfixLHS và in ra"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ArrayType(PrimitiveType("int"), 2), [Variable("arr", ArrayLiteral([IntLiteral(0), IntLiteral(0)]))])],
                    [
                        AssignmentStatement(
                            PostfixLHS(PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(1))])),
                            IntLiteral(72)
                        ),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(1))])])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "72"

def test_073():
    """Main gọi phương thức của lớp 'Utils' (U > M) ở phía trên"""
    ast = Program([
        ClassDecl("Utils", None, [
            MethodDecl(True, PrimitiveType("int"), "getConst", [], BlockStatement([], [ReturnStatement(IntLiteral(73))]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [PostfixExpression(Identifier("Utils"), [MethodCall("getConst", [])])])
                    ]))
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "73"

def test_074():
    """Vòng lặp For duyệt mảng tính tổng"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [
                        VariableDecl(False, ArrayType(PrimitiveType("int"), 3), [Variable("nums", ArrayLiteral([IntLiteral(20), IntLiteral(30), IntLiteral(24)]))]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("i"), Variable("sum", IntLiteral(0))])
                    ],
                    [
                        ForStatement("i", IntLiteral(0), "to", IntLiteral(2),
                            AssignmentStatement(IdLHS("sum"),
                                BinaryOp(Identifier("sum"), "+", PostfixExpression(Identifier("nums"), [ArrayAccess(Identifier("i"))]))
                            )
                        ),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [Identifier("sum")])]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "74"

def test_075():
    """Mảng các đối tượng: staff[0].id"""
    ast = Program([
        ClassDecl("Worker", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("id", IntLiteral(75))])
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ArrayType(ClassType("Worker"), 1), [Variable("staff", ArrayLiteral([ObjectCreation("Worker", [])]))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [
                                PostfixExpression(Identifier("staff"), [ArrayAccess(IntLiteral(0)), MemberAccess("id")])
                            ])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "75"

def test_076():
    """Gọi phương thức và truy cập mảng trả về: Utils.getArray()[0]"""
    ast = Program([
        ClassDecl("Utils", None, [
            MethodDecl(True, ArrayType(PrimitiveType("int"), 2), "getArray", [],
                BlockStatement([], [ReturnStatement(ArrayLiteral([IntLiteral(76), IntLiteral(0)]))]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [
                            PostfixExpression(Identifier("Utils"), [MethodCall("getArray", []), ArrayAccess(IntLiteral(0))])
                        ])
                    ]))
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "76"

def test_077():
    """Boolean array và IfStatement: if (flags[0])"""
    ast = Program([
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ArrayType(PrimitiveType("boolean"), 1), [Variable("flags", ArrayLiteral([BoolLiteral(True)]))])],
                    [
                        IfStatement(
                            PostfixExpression(Identifier("flags"), [ArrayAccess(IntLiteral(0))]),
                            MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [IntLiteral(77)])])),
                            None
                        )
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "77"

def test_078():
    """Cập nhật mảng của một đối tượng: obj.data[0] = val"""
    ast = Program([
        ClassDecl("Test", None, [
            AttributeDecl(False, False, ArrayType(PrimitiveType("int"), 1), [Attribute("data", ArrayLiteral([IntLiteral(0)]))])
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("Test"), [Variable("s", ObjectCreation("Test", []))])],
                    [
                        AssignmentStatement(
                            PostfixLHS(PostfixExpression(Identifier("s"), [MemberAccess("data"), ArrayAccess(IntLiteral(0))])),
                            IntLiteral(78)
                        ),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("s"), [MemberAccess("data"), ArrayAccess(IntLiteral(0))])])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "78"

def test_079():
    """Sử dụng 'this' để truy cập mảng của chính lớp đó"""
    ast = Program([
        ClassDecl("Worker", None, [
            AttributeDecl(False, False, ArrayType(PrimitiveType("int"), 1), [Attribute("tasks", ArrayLiteral([IntLiteral(79)]))]),
            MethodDecl(False, PrimitiveType("void"), "show", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [PostfixExpression(ThisExpression(), [MemberAccess("tasks"), ArrayAccess(IntLiteral(0))])])
                    ]))
                ]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("Worker"), [Variable("w", ObjectCreation("Worker", []))])],
                    [MethodInvocationStatement(PostfixExpression(Identifier("w"), [MethodCall("show", [])]))]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "79"

def test_080():
    """Chaining phức tạp: Utils.getWorker().id"""
    ast = Program([
        ClassDecl("Worker", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("id", IntLiteral(80))])
        ]),
        ClassDecl("Utils", None, [
            MethodDecl(True, ClassType("Worker"), "make", [], BlockStatement([], [ReturnStatement(ObjectCreation("Worker", []))]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [
                            PostfixExpression(Identifier("Utils"), [MethodCall("make", []), MemberAccess("id")])
                        ])
                    ]))
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "80"

def test_081():
    """Kế thừa cơ bản: Lớp con truy cập thuộc tính của lớp cha"""
    ast = Program([
        ClassDecl("SuperBase", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("baseVal", IntLiteral(81))])
        ]),
        ClassDecl("SubClass", "SuperBase", []),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("SubClass"), [Variable("obj", ObjectCreation("SubClass", []))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("obj"), [MemberAccess("baseVal")])])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "81"

def test_082():
    """Ghi đè phương thức (Method Overriding)"""
    ast = Program([
        ClassDecl("SuperBase", None, [
            MethodDecl(False, PrimitiveType("int"), "getValue", [], BlockStatement([], [ReturnStatement(IntLiteral(0))]))
        ]),
        ClassDecl("SubClass", "SuperBase", [
            MethodDecl(False, PrimitiveType("int"), "getValue", [], BlockStatement([], [ReturnStatement(IntLiteral(82))]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("SuperBase"), [Variable("obj", ObjectCreation("SubClass", []))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("obj"), [MethodCall("getValue", [])])])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "82"

def test_083():
    """Đa hình với mảng: Mảng kiểu lớp cha chứa đối tượng lớp con"""
    ast = Program([
        ClassDecl("SuperShape", None, [
            MethodDecl(False, PrimitiveType("int"), "area", [], BlockStatement([], [ReturnStatement(IntLiteral(0))]))
        ]),
        ClassDecl("SubSquare", "SuperShape", [
            MethodDecl(False, PrimitiveType("int"), "area", [], BlockStatement([], [ReturnStatement(IntLiteral(83))]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ArrayType(ClassType("SuperShape"), 1), [Variable("shapes", ArrayLiteral([ObjectCreation("SubSquare", [])]))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [
                                PostfixExpression(Identifier("shapes"), [ArrayAccess(IntLiteral(0)), MethodCall("area", [])])
                            ])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "83"

def test_084():
    """Constructor trong kế thừa: Gọi ngầm định (hoặc khởi tạo qua lớp con)"""
    ast = Program([
        ClassDecl("SuperBase", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("x")])
        ]),
        ClassDecl("SubClass", "SuperBase", [
            ConstructorDecl("SubClass", [Parameter(PrimitiveType("int"), "v")],
                BlockStatement([], [
                    AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(), [MemberAccess("x")])), Identifier("v"))
                ]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("SubClass"), [Variable("obj", ObjectCreation("SubClass", [IntLiteral(84)]))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("obj"), [MemberAccess("x")])])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "84"

def test_085():
    """Upcasting và gọi phương thức tĩnh (Static methods không bị ghi đè theo kiểu đa hình)"""
    ast = Program([
        ClassDecl("SuperBase", None, [
            MethodDecl(True, PrimitiveType("int"), "getStatic", [], BlockStatement([], [ReturnStatement(IntLiteral(85))]))
        ]),
        ClassDecl("SubClass", "SuperBase", [
            MethodDecl(True, PrimitiveType("int"), "getStatic", [], BlockStatement([], [ReturnStatement(IntLiteral(0))]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [PostfixExpression(Identifier("SuperBase"), [MethodCall("getStatic", [])])])
                    ]))
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "85"

def test_086():
    """Phối hợp: Kế thừa, Mảng, và Member Access liên tiếp"""
    ast = Program([
        ClassDecl("SuperItem", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("code", IntLiteral(86))])
        ]),
        ClassDecl("SubWorker", None, [
            AttributeDecl(False, False, ArrayType(ClassType("SuperItem"), 1), [Attribute("items", ArrayLiteral([ObjectCreation("SuperItem", [])]))])
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("SubWorker"), [Variable("w", ObjectCreation("SubWorker", []))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [
                                PostfixExpression(Identifier("w"), [MemberAccess("items"), ArrayAccess(IntLiteral(0)), MemberAccess("code")])
                            ])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "86"

def test_087():
    """Ghi đè phương thức và sử dụng tham số đối tượng"""
    ast = Program([
        ClassDecl("SuperBase", None, [
            MethodDecl(False, PrimitiveType("int"), "process", [Parameter(PrimitiveType("int"), "n")], BlockStatement([], [ReturnStatement(Identifier("n"))]))
        ]),
        ClassDecl("SubCalc", "SuperBase", [
            MethodDecl(False, PrimitiveType("int"), "process", [Parameter(PrimitiveType("int"), "n")],
                BlockStatement([], [ReturnStatement(BinaryOp(Identifier("n"), "+", IntLiteral(7)))]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("SuperBase"), [Variable("c", ObjectCreation("SubCalc", []))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("c"), [MethodCall("process", [IntLiteral(80)])])])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "87"

def test_088():
    """Tham số là kiểu lớp cha nhưng truyền đối tượng lớp con (Upcasting)"""
    ast = Program([
        ClassDecl("SuperBase", None, [
            MethodDecl(False, PrimitiveType("int"), "code", [], BlockStatement([], [ReturnStatement(IntLiteral(88))]))
        ]),
        ClassDecl("SubClass", "SuperBase", []),
        ClassDecl("Utils", None, [
            MethodDecl(True, PrimitiveType("void"), "process", [Parameter(ClassType("SuperBase"), "obj")],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [PostfixExpression(Identifier("obj"), [MethodCall("code", [])])])
                    ]))
                ]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("SubClass"), [Variable("s", ObjectCreation("SubClass", []))])],
                    [MethodInvocationStatement(PostfixExpression(Identifier("Utils"), [MethodCall("process", [Identifier("s")])]))]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "88"

def test_089():
    """Kế thừa nhiều tầng (Grandparent -> Parent -> Child)"""
    ast = Program([
        ClassDecl("SuperA", None, [AttributeDecl(False, False, PrimitiveType("int"), [Attribute("a", IntLiteral(40))])]),
        ClassDecl("SubB", "SuperA", [AttributeDecl(False, False, PrimitiveType("int"), [Attribute("b", IntLiteral(49))])]),
        ClassDecl("SubC", "SubB", []),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("SubC"), [Variable("obj", ObjectCreation("SubC", []))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [
                                BinaryOp(PostfixExpression(Identifier("obj"), [MemberAccess("a")]), "+", PostfixExpression(Identifier("obj"), [MemberAccess("b")]))
                            ])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "89"
def test_090():
    """Đa hình & Factory Pattern: Phương thức tĩnh trả về lớp con nhưng kiểu khai báo là lớp cha"""
    ast = Program([
        ClassDecl("Z_SuperBase", None, [
            # Khai báo phương thức ở lớp cha để Static Checker cho phép gọi
            MethodDecl(False, PrimitiveType("int"), "getValue", [],
                BlockStatement([], [ReturnStatement(IntLiteral(0))]))
        ]),
        ClassDecl("Z_SubClass", "Z_SuperBase", [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("val", IntLiteral(90))]),
            # Ghi đè phương thức để trả về giá trị thực tế của lớp con
            MethodDecl(False, PrimitiveType("int"), "getValue", [],
                BlockStatement([], [
                    ReturnStatement(PostfixExpression(ThisExpression(), [MemberAccess("val")]))
                ]))
        ]),
        ClassDecl("Z_Utils", None, [
            # Factory method trả về SubClass nhưng danh nghĩa là SuperBase
            MethodDecl(True, ClassType("Z_SuperBase"), "create", [],
                BlockStatement([], [ReturnStatement(ObjectCreation("Z_SubClass", []))]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("Z_SuperBase"), [Variable("b", PostfixExpression(Identifier("Z_Utils"), [MethodCall("create", [])]))])],
                    [
                        # Gọi getValue() - Đa hình sẽ tự chọn phương thức của SubClass tại Runtime
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("b"), [MethodCall("getValue", [])])])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "90"

def test_091():
    """Đệ quy: Tính giai thừa (Static call)"""
    ast = Program([
        ClassDecl("Z_Math", None, [
            MethodDecl(True, PrimitiveType("int"), "fact", [Parameter(PrimitiveType("int"), "n")],
                BlockStatement([], [
                    IfStatement(
                        BinaryOp(Identifier("n"), "<=", IntLiteral(1)),
                        ReturnStatement(IntLiteral(1)),
                        ReturnStatement(BinaryOp(Identifier("n"), "*",
                            PostfixExpression(Identifier("Z_Math"), [MethodCall("fact", [BinaryOp(Identifier("n"), "-", IntLiteral(1))])])
                        ))
                    )
                ]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [PostfixExpression(Identifier("Z_Math"), [MethodCall("fact", [IntLiteral(5)])])])
                    ]))
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "120"

def test_092():
    """Truy cập Attribute qua 'this' và thực hiện gán"""
    ast = Program([
        ClassDecl("Z_Counter", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("count", IntLiteral(0))]),
            MethodDecl(False, PrimitiveType("void"), "setVal", [Parameter(PrimitiveType("int"), "v")],
                BlockStatement([], [
                    AssignmentStatement(
                        PostfixLHS(PostfixExpression(ThisExpression(), [MemberAccess("count")])),
                        Identifier("v")
                    )
                ])),
            MethodDecl(False, PrimitiveType("int"), "getVal", [],
                BlockStatement([], [ReturnStatement(PostfixExpression(ThisExpression(), [MemberAccess("count")]))]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("Z_Counter"), [Variable("c", ObjectCreation("Z_Counter", []))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("c"), [MethodCall("setVal", [IntLiteral(92)])])),
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("c"), [MethodCall("getVal", [])])])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "92"

def test_093():
    """Stress test Chaining với 'this': this.content[0].read()"""
    ast = Program([
        ClassDecl("Z_Item", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("val", IntLiteral(93))]),
            MethodDecl(False, PrimitiveType("int"), "read", [],
                BlockStatement([], [ReturnStatement(PostfixExpression(ThisExpression(), [MemberAccess("val")]))]))
        ]),
        ClassDecl("Z_Box", None, [
            AttributeDecl(False, False, ArrayType(ClassType("Z_Item"), 1), [Attribute("content", ArrayLiteral([ObjectCreation("Z_Item", [])]))]),
            MethodDecl(False, PrimitiveType("int"), "open", [],
                BlockStatement([], [
                    ReturnStatement(PostfixExpression(ThisExpression(), [
                        MemberAccess("content"), ArrayAccess(IntLiteral(0)), MethodCall("read", [])
                    ]))
                ]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("Z_Box"), [Variable("b", ObjectCreation("Z_Box", []))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("b"), [MethodCall("open", [])])])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "93"

def test_094():
    """Shadowing: Phân biệt Attribute 'id' và Parameter 'id' bằng this"""
    ast = Program([
        ClassDecl("Main", None, [
                MethodDecl(True, PrimitiveType("void"), "main", [],
                    BlockStatement(
                        [VariableDecl(False, ClassType("Z_Worker"), [Variable("w", ObjectCreation("Z_Worker", []))])],
                        [
                            MethodInvocationStatement(PostfixExpression(Identifier("w"), [MethodCall("init", [IntLiteral(94)])])),
                            MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                                MethodCall("writeInt", [PostfixExpression(Identifier("w"), [MemberAccess("id")])])
                            ]))
                        ]
                    )
                )
            ]),
        ClassDecl("Z_Worker", None, [
            AttributeDecl(False, False, PrimitiveType("int"), [Attribute("id", IntLiteral(0))]),
            MethodDecl(False, PrimitiveType("void"), "init", [Parameter(PrimitiveType("int"), "id")],
                BlockStatement([], [
                    AssignmentStatement(
                        PostfixLHS(PostfixExpression(ThisExpression(), [MemberAccess("id")])),
                        Identifier("id")
                    )
                ]))
        ])

    ])
    assert CodeGenerator().generate_and_run(ast) == "94"

def test_095():
    """Static attribute: Truy cập qua tên lớp Z_Global"""
    ast = Program([
        ClassDecl("Z_Global", None, [
            AttributeDecl(True, False, PrimitiveType("int"), [Attribute("val", IntLiteral(95))])
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [PostfixExpression(Identifier("Z_Global"), [MemberAccess("val")])])
                    ]))
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "95"

def test_096():
    """Phép tính phức tạp kết hợp Array và Attribute tĩnh của lớp Z_Const"""
    ast = Program([
        ClassDecl("Z_Const", None, [
            AttributeDecl(True, False, PrimitiveType("int"), [Attribute("BASE", IntLiteral(90))])
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ArrayType(PrimitiveType("int"), 1), [Variable("arr", ArrayLiteral([IntLiteral(6)]))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [
                                BinaryOp(PostfixExpression(Identifier("Z_Const"), [MemberAccess("BASE")]), "+", PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(0))]))
                            ])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "96"

def test_097():
    """Method trả về mảng và truy cập chỉ số ngay lập tức"""
    ast = Program([
        ClassDecl("Z_Provider", None, [
            MethodDecl(True, ArrayType(PrimitiveType("int"), 1), "data", [],
                BlockStatement([], [ReturnStatement(ArrayLiteral([IntLiteral(97)]))]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [
                            PostfixExpression(Identifier("Z_Provider"), [MethodCall("data", []), ArrayAccess(IntLiteral(0))])
                        ])
                    ]))
                ])
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "97"

def test_098():
    """Kế thừa: Lớp con Z_Child dùng 'this' gọi phương thức của lớp cha Z_Parent"""
    ast = Program([
        ClassDecl("Z_Parent", None, [
            MethodDecl(False, PrimitiveType("int"), "getVal", [], BlockStatement([], [ReturnStatement(IntLiteral(98))]))
        ]),
        ClassDecl("Z_Child", "Z_Parent", [
            MethodDecl(False, PrimitiveType("void"), "show", [],
                BlockStatement([], [
                    MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                        MethodCall("writeInt", [PostfixExpression(ThisExpression(), [MethodCall("getVal", [])])])
                    ]))
                ]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("Z_Child"), [Variable("c", ObjectCreation("Z_Child", []))])],
                    [MethodInvocationStatement(PostfixExpression(Identifier("c"), [MethodCall("show", [])]))]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "98"

def test_099():
    """Đa hình: Lớp cha Z_Base gọi phương thức 'this.hook()' bị lớp con Z_Derived ghi đè"""
    ast = Program([
        ClassDecl("Z_Base", None, [
            MethodDecl(False, PrimitiveType("void"), "hook", [], BlockStatement([], [])),
            MethodDecl(False, PrimitiveType("void"), "run", [],
                BlockStatement([], [MethodInvocationStatement(PostfixExpression(ThisExpression(), [MethodCall("hook", [])]))]))

        ]),
        ClassDecl("Z_Derived", "Z_Base", [
            MethodDecl(False, PrimitiveType("void"), "hook", [],
                BlockStatement([], [MethodInvocationStatement(PostfixExpression(Identifier("io"), [MethodCall("writeInt", [IntLiteral(99)])]))]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("Z_Base"), [Variable("obj", ObjectCreation("Z_Derived", []))])],
                    [MethodInvocationStatement(PostfixExpression(Identifier("obj"), [MethodCall("run", [])]))]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "99"

def test_100():
    """Final Stress Test: Chaining qua This, Array và Static Access"""
    ast = Program([
        ClassDecl("Z_Final", None, [
            AttributeDecl(False, False, ArrayType(PrimitiveType("int"), 1), [Attribute("data", ArrayLiteral([IntLiteral(100)]))]),
            MethodDecl(False, PrimitiveType("int"), "read", [],
                BlockStatement([], [
                    ReturnStatement(PostfixExpression(ThisExpression(), [MemberAccess("data"), ArrayAccess(IntLiteral(0))]))
                ]))
        ]),
        ClassDecl("Main", None, [
            MethodDecl(True, PrimitiveType("void"), "main", [],
                BlockStatement(
                    [VariableDecl(False, ClassType("Z_Final"), [Variable("fObj", ObjectCreation("Z_Final", []))])],
                    [
                        MethodInvocationStatement(PostfixExpression(Identifier("io"), [
                            MethodCall("writeInt", [PostfixExpression(Identifier("fObj"), [MethodCall("read", [])])])
                        ]))
                    ]
                )
            )
        ])
    ])
    assert CodeGenerator().generate_and_run(ast) == "100"

# TODO: Add more test cases here
# Students should implement at least 100 test cases covering:
# - All literal types (int, float, boolean, string, array, nil)
# - Variable declarations and assignments
# - Binary operations (+, -, *, /, %, ==, !=, <, >, <=, >=, &&, ||)
# - Unary operations (-, +, !)
# - Control flow (if, for, break, continue)
# - Return statements
# - Method calls (static and instance)
# - Member access
# - Array access
# - Object creation
# - This expression
# - Constructors and destructors
# - Inheritance and polymorphism

