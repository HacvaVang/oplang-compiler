.source Z_Counter.java
.class public Z_Counter
.super java/lang/Object
.field count I

.method public <init>()V
.var 0 is this LZ_Counter; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	aload_0
	iconst_0
	putfield Z_Counter/count I
	return
Label1:
.limit stack 2
.limit locals 1
.end method

.method public setVal(I)V
.var 0 is this LZ_Counter; from Label0 to Label1
.var 1 is v I from Label0 to Label1
Label0:
	aload_0
	iload_1
	putfield Z_Counter/count I
	return
Label1:
.limit stack 2
.limit locals 2
.end method

.method public getVal()I
.var 0 is this LZ_Counter; from Label0 to Label1
Label0:
	aload_0
	getfield Z_Counter/count I
	ireturn
Label1:
.limit stack 1
.limit locals 1
.end method
