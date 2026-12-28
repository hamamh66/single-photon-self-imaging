"""H. Hamam | MIT | Three-order camera tests. Run with Python 3 and NumPy."""
from math import pi, sqrt, sin, cos, comb
import numpy as np

def distances(p, theta, u):
    h = theta/2
    scale = 2*sqrt(2*p*(1-p))/pi
    fixed = 2*scale*abs(sin(h)*sin(u))
    free = scale*abs(abs(cos(u+h))-abs(cos(u-h)))
    return fixed, free, scale*abs(sin(theta))

def check():
    rng = np.random.default_rng(10803)
    x = (np.arange(2048)+0.5)*2*pi/2048
    errors = []
    for p,theta,u in rng.uniform([0,0,0],[1,2*pi,2*pi],(200,3)):
        def density(t):
            return abs(sqrt(p)+sqrt(2*(1-p))*np.cos(x)*np.exp(1j*t))**2
        a,b = density(u+theta/2),density(u-theta/2)
        tv = np.array([np.mean(abs(a-np.roll(b,k)))/2 for k in range(0,len(x),16)])
        fixed,free,peak = distances(p,theta,u)
        F = p*p+(1-p)**2+2*p*(1-p)*abs(cos(theta))
        assert abs(distances(p,theta,pi/2-theta/2)[1]-peak)<1e-12
        assert 2/pi*sqrt(max(0,1-F))-1e-12 <= peak <= 2*sqrt(2)/pi*sqrt(max(0,1-F))+1e-12
        errors.append(max(abs(tv[0]-fixed),abs(tv.min()-free)))
    print("200 cases, 2048 positions, 128 shifts. Maximum TV residual",max(errors))
    assert max(errors)<5e-7
    D = 2*sqrt(2)/pi*0.6980640319233435
    L = 1/(1-sqrt(1-1/1.265**2))
    print("TE: L/4, L/8, registered and shift-minimized peaks", L/4,L/8,D,D/sqrt(2))
    r=(1+D)/2
    def error(n):
        return sum(comb(n,k)*r**k*(1-r)**(n-k)*(0.5 if 2*k==n else 1) for k in range(n//2+1))
    n=next(n for n in range(1,100) if error(n)<=.01)
    print("Two bins: N and errors at N-1 and N", n,error(n-1),error(n))

if __name__ == '__main__':
    check()
