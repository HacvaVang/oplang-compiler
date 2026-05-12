.source SubCalc.java
.class public SubCalc
.super SuperBase

.method public <init>()V
.var 0 is this LSubCalc; from Label0 to Label1
Label0:
	aload_0
	invokespecial SuperBase/<init>()V
	return
Label1:
.limit stack 1
.limit locals 1
.end method

.method public process(I)I
.var 0 is this LSubCalc; from Label0 to Label1
.var 1 is n I from Label0 to Label1
Label0:
	iload_1
	bipush 7
	iadd
	ireturn
Label1:
.limit stack 2
.limit locals 2
.end method
