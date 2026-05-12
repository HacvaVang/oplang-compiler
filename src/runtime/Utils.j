.source Utils.java
.class public Utils
.super java/lang/Object

.method public <init>()V
.var 0 is this LUtils; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	return
Label1:
.limit stack 1
.limit locals 1
.end method

.method public static process(LSuperBase;)V
.var 0 is obj LSuperBase; from Label0 to Label1
Label0:
	aload_0
	invokevirtual SuperBase/code()I
	invokestatic io/writeInt(I)V
	return
Label1:
.limit stack 1
.limit locals 1
.end method
