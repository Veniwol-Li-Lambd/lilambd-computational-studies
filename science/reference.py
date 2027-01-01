"""Independent reference formulas for five synthetic computational studies."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


def dam_reference(edges, h_left, h_right, g, time):
    c = math.sqrt(g*h_left)
    if h_right:
        def balance(h):
            return 2*(c-math.sqrt(g*h))-(h-h_right)*math.sqrt(g*(1/h+1/h_right)/2)
        star = brentq(balance, h_right, h_left, xtol=1e-14)
        velocity = 2*(c-math.sqrt(g*star))
        tail = velocity-math.sqrt(g*star)
        front = star*velocity/(star-h_right)
    else:
        star = velocity = 0.
        tail = front = 2*c
    def state(x):
        speed = x/time
        if speed < -c:
            return h_left, 0.
        if speed < tail:
            h = (2*c-speed)**2/(9*g)
            return h, h*2*(c+speed)/3
        if speed < front:
            return star, star*velocity
        return h_right, 0.
    waves = np.array([-c, tail, front])*time
    result = []
    for a,b in zip(edges[:-1],edges[1:]):
        points = [p for p in sorted(set(waves)) if a < p < b]
        result.append([quad(lambda x: state(x)[i], a,b,points=points,epsabs=1e-12)[0]/(b-a) for i in range(2)])
    return np.array(result)


def mirror_reference(wavelengths, design, high, low, incident, substrate, pairs, angle, scale, pol):
    w = np.asarray(wavelengths)
    indices = [incident]+[high,low]*pairs+[substrate]
    kz = np.sqrt(np.array(indices)**2-(incident*np.sin(angle))**2)
    admittance = kz if pol == "s" else np.array(indices)**2/kz
    matrix = np.zeros((len(w),2,2),complex)
    matrix[:,0,0] = matrix[:,1,1] = 1
    for j in range(1,len(indices)-1):
        phase = 2*np.pi*kz[j]*design*scale/(4*indices[j]*w)
        layer = np.empty_like(matrix)
        layer[:,0,0] = layer[:,1,1] = np.cos(phase)
        layer[:,0,1] = 1j*np.sin(phase)/admittance[j]
        layer[:,1,0] = 1j*np.sin(phase)*admittance[j]
        matrix = matrix @ layer
    y = (matrix[:,1,0]+matrix[:,1,1]*admittance[-1])/(matrix[:,0,0]+matrix[:,0,1]*admittance[-1])
    return abs((admittance[0]-y)/(admittance[0]+y))**2


def beam_reference(length,width,height,E,rho,count):
    roots=[brentq(lambda b: np.cos(b)+1/np.cosh(b), (i-.5)*np.pi-.5,(i-.5)*np.pi+.5) for i in range(1,count+1)]
    I=width*height**3/12
    return np.array(roots)**2*np.sqrt(E*I/(rho*width*height))/(2*np.pi*length**2)


def modal_reference(natural, residues, excitation, alpha, beta):
    wn=2*np.pi*np.asarray(natural)
    w=2*np.pi*np.asarray(excitation)[:,None]
    return np.sum(np.asarray(residues)/(wn**2-w**2+1j*w*(alpha+beta*wn**2)),axis=1)


def barrier_reference(k0, sigma, height, width):
    def transmission(k):
        E=k*k/2
        if E <= 0:
            return 0. if height else 1.
        if abs(E-height) < 1e-10:
            return 1/(1+height*height*width*width/(2*E))
        wave=math.sqrt(2*abs(E-height))*width
        factor=math.sin(wave) if E>height else math.sinh(wave)
        return 1/(1+height**2*factor**2/(4*E*abs(E-height)))
    lo=max(-8,-k0/sigma)
    pdf=lambda z: math.exp(-z*z/2)
    return quad(lambda z: pdf(z)*transmission(k0+sigma*z),lo,8,epsabs=1e-11)[0]/quad(pdf,lo,8,epsabs=1e-12)[0]


def ellipse_bin_reference(ellipses, angle, edge_left, edge_right):
    integral=0.
    for amplitude,a,b,cx,cy,phi in ellipses:
        radius=math.hypot(a*math.cos(angle-phi),b*math.sin(angle-phi))
        centre=cx*math.cos(angle)+cy*math.sin(angle)
        left=max(edge_left,centre-radius)
        right=min(edge_right,centre+radius)
        if left<right:
            def chord(t):
                return amplitude*2*a*b/radius*math.sqrt(max(0,1-((t-centre)/radius)**2))
            integral+=quad(chord,left,right,epsabs=1e-11)[0]
    return integral/(edge_right-edge_left)

