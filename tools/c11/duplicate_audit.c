#define _POSIX_C_SOURCE 200809L
/* duplicate_audit: dhash frames via ffmpeg pipe, report replayed spans. C11. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int main(int argc,char**argv){if(argc<2||!strcmp(argv[1],"--help")){printf("usage: duplicate_audit VIDEO [fps]\n");return argc<2?2:0;}
double fps=argc>2?atof(argv[2]):2.0;char cmd[2048];
snprintf(cmd,sizeof cmd,"ffmpeg -v error -i '%s' -vf fps=%f,scale=9:8,format=gray -f rawvideo -",argv[1],fps);
FILE*p=popen(cmd,"r");if(!p)return 2;size_t cap=8192,n=0;uint64_t*h=malloc(cap*8);unsigned char fr[72];
while(fread(fr,1,72,p)==72){uint64_t x=0;for(int r=0;r<8;r++)for(int c=0;c<8;c++){x<<=1;if(fr[r*9+c]>fr[r*9+c+1])x|=1;}
if(n==cap){cap*=2;h=realloc(h,cap*8);}h[n++]=x;}pclose(p);
int spans=0;for(size_t i=0;i<n;i++)for(size_t j=i+(size_t)(fps*4);j<n;j++){
int d=__builtin_popcountll(h[i]^h[j]);if(d<=6){size_t k=0;while(i+k<n&&j+k<n&&__builtin_popcountll(h[i+k]^h[j+k])<=8)k++;
if(k>=fps*1.5){printf("REUSE %.1f-%.1fs replayed at %.1f-%.1fs\n",i/fps,(i+k)/fps,j/fps,(j+k)/fps);spans++;j+=k;i+=k;break;}}}
printf("%s: %d duplicate span(s), %zu frames at %.1ffps\n",spans?"REUSE":"CLEAN",spans,n,fps);free(h);return spans?4:0;}
