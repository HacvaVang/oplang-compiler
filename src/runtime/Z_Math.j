.source Z_Math.java
.class public Z_Math
.super java/lang/Object

.method public <init>()V
.var 0 is this LZ_Math; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	return
Label1:
.limit stack 1
.limit locals 1
.end method

.method public static fact(I)I
.var 0 is n I from Label0 to Label1
Label0:
	iload_0
	iconst_1
	if_icmpgt Label4
	iconst_1
	goto Label5
Label4:
	iconst_0
Label5:
	ifle Label2
	iconst_1
	ireturn
Label2:
	iload_0
	iload_0
	iconst_1
	isub
	invokestatic Z_Math/fact(I)I
	imul
	ireturn
Label3:
Label1:
.limit stack 7
.limit locals 1
.end method
