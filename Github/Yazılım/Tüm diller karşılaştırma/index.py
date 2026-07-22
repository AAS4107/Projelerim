import sys
s1, s2, isl = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
print(s1+s2 if isl=='+' else s1-s2 if isl=='-' else s1*s2 if isl=='*' else s1/s2 if s2!=0 else 'Hata')