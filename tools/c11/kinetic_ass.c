/* kinetic_ass: stdin start,end,text -> word-timed kinetic ASS. C11. */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <ctype.h>
static void ts(double t,char*b){sprintf(b,"%d:%02d:%05.2f",(int)t/3600,(int)t%3600/60,t-(int)t/60*60);}
int main(int argc,char**argv){if(argc>1&&!strcmp(argv[1],"--help")){printf("usage: kinetic_ass < lines.csv > kinetic.ass\n");return 0;}
printf("[Script Info]\nScriptType: v4.00+\nPlayResX: 1280\nPlayResY: 720\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: K,DejaVu Sans,44,&H0000FFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,3,1,2,40,40,36,1\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n");
char line[1024];while(fgets(line,sizeof line,stdin)){double s,e;char txt[768];
if(sscanf(line,"%lf,%lf,%767[^\n]",&s,&e,txt)!=3)continue;
char*words[64];int nw=0;
for(char*w=strtok(txt," ");w&&nw<64;w=strtok(NULL," "))words[nw++]=w;
if(!nw)continue;
double d=(e-s)/nw;
for(int i=0;i<nw;i++){char a[32],b[32];ts(s+i*d,a);ts(s+(i+1)*d,b);
printf("Dialogue: 0,%s,%s,K,,0,0,0,,{\\fad(60,60)\\fscx115\\fscy115}",a,b);
for(char*c=words[i];*c;c++)putchar(toupper((unsigned char)*c));
putchar('\n');}}return 0;}
