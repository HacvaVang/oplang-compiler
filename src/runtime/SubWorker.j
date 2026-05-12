.source SubWorker.java
.class public SubWorker
.super java/lang/Object
.field items [LSuperItem;

.method public <init>()V
.var 0 is this LSubWorker; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	aload_0
	iconst_1
	anewarray SuperItem
	dup
	iconst_0
	new SuperItem
	dup
	invokespecial SuperItem/<init>()V
	aastore
	putfield SubWorker/items [LSuperItem;
	return
Label1:
.limit stack 7
.limit locals 1
.end method
