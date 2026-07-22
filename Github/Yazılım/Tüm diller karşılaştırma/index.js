const s1=parseFloat(process.argv[2]), s2=parseFloat(process.argv[3]), isl=process.argv[4];
console.log(isl==='+'?s1+s2:isl==='-'?s1-s2:isl==='*'?s1*s2:s2!==0?s1/s2:'Hata');