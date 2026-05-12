.source Z_SubClass.java
.class public Z_SubClass
.super Z_SuperBase
.field val I

.method public <init>()V
.var 0 is this LZ_SubClass; from Label0 to Label1
Label0:
	aload_0
	invokespecial Z_SuperBase/<init>()V
	aload_0
	bipush 90
	putfield Z_SubClass/val I
	return
Label1:
.limit stack 2
.limit locals 1
.end method

.method public getValue()I
.var 0 is this LZ_SubClass; from Label0 to Label1
Label0:
	aload_0
	getfield Z_SubClass/val I
	ireturn
Label1:
.limit stack 1
.limit locals 1
.end method
