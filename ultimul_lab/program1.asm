bits 32
global _main
extern _exit, _printf, _scanf

section .data
    format_citire db "%d", 0
    format_scriere db "%d", 10, 0
    v_a dd 0
    v_b dd 0
    v_rezultat dd 0

section .text
_main:
    ; cin >> a
    push dword v_a
    push dword format_citire
    call _scanf
    add esp, 4 * 2

    ; cin >> b
    push dword v_b
    push dword format_citire
    call _scanf
    add esp, 4 * 2

    ; rezultat = expresie
    mov eax, [v_a]
    push eax
    mov eax, [v_b]
    push eax
    mov eax, 2
    mov ebx, eax
    pop eax
    imul eax, ebx
    mov ebx, eax
    pop eax
    add eax, ebx
    mov [v_rezultat], eax

    ; cout << rezultat
    push dword [v_rezultat]
    push dword format_scriere
    call _printf
    add esp, 4 * 2

    push dword 0
    call _exit
