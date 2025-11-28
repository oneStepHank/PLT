#include <stdio.h>

void inc(int* x){
    printf("x의 주소 (지역변수): %p\n", (void*)&x);
    printf("x가 가진 값 (a의 주소): %p\n", (void*)x);
    printf("*x의 값 (a의 실제 값): %d\n", *x);
    *x = *x + 1;
}
int main(){
    int a = 10;
    int *p = &a;
    printf("address of a: %p\n", (void*)&a);
    inc(&a);
    printf("pointer p: %p, *p = %d\n", (void *)p, *p);
}