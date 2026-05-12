.source Z_Item.java
.class public Z_Item
.super java/lang/Object
.field val I

.method public <init>()V
.var 0 is this LZ_Item; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	aload_0
	bipush 93
	putfield Z_Item/val I
	return
Label1:
.limit stack 2
.limit locals 1
.end method

.method public read()I
.var 0 is this LZ_Item; from Label0 to Label1
Label0:
	aload_0
	getfield Z_Item/val I
	ireturn
Label1:
.limit stack 1
.limit locals 1
.end method
