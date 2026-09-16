#include <stdio.h>
int main(){ int year; 
printf("enter year\n");
 scanf("%d",&year); 
if ((year%100==0&&year%400==0)||(year%100!=0&&year%4==0)){

printf("this year is leap year%d\n",year); }
else 
{ printf("this year is not leap year%d\n",year) ;}
return 0 ;
}
