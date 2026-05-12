.source SubB.java
.class public SubB
.super SuperA
.field b I

.method public <init>()V
.var 0 is this LSubB; from Label0 to Label1
Label0:
	aload_0
	invokespecial SuperA/<init>()V
	aload_0
	bipush 49
	putfield SubB/b I
	return
Label1:
.limit stack 2
.limit locals 1
.end method
