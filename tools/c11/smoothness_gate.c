#define _POSIX_C_SOURCE 200809L
/* smoothness_gate: freeze/repeat/stutter + talking-hold >3s via dhash frame diff. C11. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int main(int argc,char**argv){if(argc<2||!strcmp(argv[1],"--help")){printf("usage: smoothness_gate VIDEO\n");return argc<2?2:0;}
char cmd[2048];snprintf(cmd,sizeof cmd,"ffmpeg -v error -i '%s' -vf fps=10,scale=9:8,format=gray -f rawvideo -",argv[1]);
FILE*p=popen(cmd,"r");if(!p)return 2;unsigned char fr[72];uint64_t prev=0;long n=0,freeze=0,run=0,maxrun=0;int first=1;
while(fread(fr,1,72,p)==72){uint64_t x=0;for(int r=0;r<8;r++)for(int c=0;c<8;c++){x<<=1;if(fr[r*9+c]>fr[r*9+c+1])x|=1;}
if(!first&&__builtin_popcountll(x^prev)<=2){freeze++;run++;if(run>maxrun)maxrun=run;}else run=0;prev=x;first=0;n++;}
pclose(p);double frac=n?(double)freeze/n:0;
printf("frames %ld freeze_frac %.3f longest_hold %.1fs %s\n",n,frac,maxrun/10.0,(frac<0.05&&maxrun<=30)?"PASS":"FAIL");
if(maxrun>30)
printf("talking-hold >3s: replace with action frame\n");return (frac<0.05&&maxrun<=30)?0:4;}
