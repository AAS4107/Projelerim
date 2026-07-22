#include <stdio.h>
#include <stdlib.h>
int main(int c, char *v[]){
if(c<4)return 0;
double s1=atof(v[1]),s2=atof(v[2]);char i=v[3][0];
if(i=='+')printf("%.2f\n",s1+s2);else if(i=='-')printf("%.2f\n",s1-s2);else if(i=='*')printf("%.2f\n",s1*s2);else if(i=='/'){(s2!=0)?printf("%.2f\n",s1/s2):printf("Hata\n");}
return 0;}