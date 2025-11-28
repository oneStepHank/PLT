	.section	__TEXT,__text,regular,pure_instructions
	.build_version macos, 26, 0	sdk_version 26, 1
	.globl	_inc                            ; -- Begin function inc
	.p2align	2
_inc:                                   ; @inc
	.cfi_startproc
; %bb.0:
	sub	sp, sp, #32
	stp	x29, x30, [sp, #16]             ; 16-byte Folded Spill
	add	x29, sp, #16
	.cfi_def_cfa w29, 16
	.cfi_offset w30, -8
	.cfi_offset w29, -16
	add	x8, sp, #8
	str	x0, [sp, #8]
	mov	x9, sp
	str	x8, [x9]
	adrp	x0, l_.str@PAGE
	add	x0, x0, l_.str@PAGEOFF
	bl	_printf
	ldr	x8, [sp, #8]
	mov	x9, sp
	str	x8, [x9]
	adrp	x0, l_.str.1@PAGE
	add	x0, x0, l_.str.1@PAGEOFF
	bl	_printf
	ldr	x8, [sp, #8]
	ldr	w8, [x8]
                                        ; kill: def $x8 killed $w8
	mov	x9, sp
	str	x8, [x9]
	adrp	x0, l_.str.2@PAGE
	add	x0, x0, l_.str.2@PAGEOFF
	bl	_printf
	ldr	x8, [sp, #8]
	ldr	w8, [x8]
	add	w8, w8, #1
	ldr	x9, [sp, #8]
	str	w8, [x9]
	ldp	x29, x30, [sp, #16]             ; 16-byte Folded Reload
	add	sp, sp, #32
	ret
	.cfi_endproc
                                        ; -- End function
	.globl	_main                           ; -- Begin function main
	.p2align	2
_main:                                  ; @main
	.cfi_startproc
; %bb.0:
	sub	sp, sp, #64
	stp	x29, x30, [sp, #48]             ; 16-byte Folded Spill
	add	x29, sp, #48
	.cfi_def_cfa w29, 16
	.cfi_offset w30, -8
	.cfi_offset w29, -16
	sub	x8, x29, #4
	str	x8, [sp, #24]                   ; 8-byte Folded Spill
	mov	w9, #10                         ; =0xa
	stur	w9, [x29, #-4]
	mov	x9, x8
	stur	x9, [x29, #-16]
	mov	x9, sp
	str	x8, [x9]
	adrp	x0, l_.str.3@PAGE
	add	x0, x0, l_.str.3@PAGEOFF
	bl	_printf
	ldr	x0, [sp, #24]                   ; 8-byte Folded Reload
	bl	_inc
	ldur	x10, [x29, #-16]
	ldur	x8, [x29, #-16]
	ldr	w8, [x8]
                                        ; kill: def $x8 killed $w8
	mov	x9, sp
	str	x10, [x9]
	str	x8, [x9, #8]
	adrp	x0, l_.str.4@PAGE
	add	x0, x0, l_.str.4@PAGEOFF
	bl	_printf
	mov	w0, #0                          ; =0x0
	ldp	x29, x30, [sp, #48]             ; 16-byte Folded Reload
	add	sp, sp, #64
	ret
	.cfi_endproc
                                        ; -- End function
	.section	__TEXT,__cstring,cstring_literals
l_.str:                                 ; @.str
	.asciz	"x\354\235\230 \354\243\274\354\206\214 (\354\247\200\354\227\255\353\263\200\354\210\230): %p\n"

l_.str.1:                               ; @.str.1
	.asciz	"x\352\260\200 \352\260\200\354\247\204 \352\260\222 (a\354\235\230 \354\243\274\354\206\214): %p\n"

l_.str.2:                               ; @.str.2
	.asciz	"*x\354\235\230 \352\260\222 (a\354\235\230 \354\213\244\354\240\234 \352\260\222): %d\n"

l_.str.3:                               ; @.str.3
	.asciz	"address of a: %p\n"

l_.str.4:                               ; @.str.4
	.asciz	"pointer p: %p, *p = %d\n"

.subsections_via_symbols
