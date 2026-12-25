def wtax(m):
    """근로소득 간이세액표(공제대상가족 1명) 월 세액. m=월급여(원)"""
    if m>=1e7: return 1507400+(25000+(m-1e7)*.98*.35 if m>1e7 else 0)   # 1,400만 원 이하 구간
    st=1e4 if m<3e6 else 2e4
    if m<1.5e6: return 0
    a=(m//st*st+st/2)*12
    d = 3.5e6+(a-5e6)*.4 if a<=15e6 else 7.5e6+(a-15e6)*.15 if a<=45e6 else 12e6+(a-45e6)*.05 if a<=1e8 else 14.75e6+(a-1e8)*.02
    pen=min(a/12,4.49e6)*.045*12
    s = 3.1e6+a*.04 if a<=3e7 else 3.1e6+a*.04-(a-3e7)*.05 if a<=4.5e7 else 3.1e6+a*.015 if a<=7e7 else 3.1e6+a*.005
    b=max(0,a-d-1.5e6-pen-s)
    t = b*.06 if b<=14e6 else b*.15-1.26e6 if b<=5e7 else b*.24-5.76e6 if b<=8.8e7 else b*.35-15.44e6
    c = t*.55 if t<=5e5 else 275e3+(t-5e5)*.3
    return max(0,t-min(c,66e4 if a<=5.5e7 else 63e4 if a<=7e7 else 50e4))/12//10*10
def net(annual):
    m=annual/12; p=min(m,6.59e6)*.0475; h=m*.03595
    return m-p-h*1.1314-m*.009-wtax(m)*1.1
if __name__=='__main__':
    for m in (2e6,2.5e6,3e6,3.5e6,4e6,5e6,6e6,7e6,8e6,9999999): print(int(m), int(wtax(m)), round(net(m*12)))
