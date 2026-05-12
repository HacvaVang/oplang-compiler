.source Z_Child.java
.class public Z_Child
.super Z_Parent

.method public <init>()V
.var 0 is this LZ_Child; from Label0 to Label1
Label0:
	aload_0
	invokespecial Z_Parent/<init>()V
	return
Label1:
.limit stack 1
.limit locals 1
.end method

.method public show()V
.var 0 is this LZ_Child; from Label0 to Label1
Label0:
	aload_0
	invokevirtual Z_Child/getVal()I
	invokestatic io/writeInt(I)V
	return
Label1:
.limit stack 1
.limit locals 1
.end method
