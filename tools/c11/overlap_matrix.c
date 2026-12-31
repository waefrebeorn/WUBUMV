/* overlap_matrix: stdin rows take,syllable,err_ms -> green if <=150ms. C11. */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
int main(int argc,char**argv){if(argc>1&&!strcmp(argv[1],"--help")){printf("usage: overlap_matrix < rows.csv  # take,syllable,err_ms\n");return 0;}
char line[512];int g=0,r=0;while(fgets(line,sizeof line,stdin)){char t[128],s[128];double e;
if(sscanf(line,"%127[^,],%127[^,],%lf",t,s,&e)!=3)continue;
int ok=e<=150;printf("%s %s %.0fms %s\n",t,s,e,ok?"GREEN":"RED");ok?g++:r++;}
printf("green %d red %d\n",g,r);return r?4:0;}
