def bisection(f, a, b, tol=1e-9, max_iter=200):
    fa = f(a)
    fb = f(b)
    if fa==0:
        return(a,0,None,0.0,"converged", [])
    if fb==0:
        return(b,0,None,0.0,"converged", [])
    if fa*fb>0:
        return(None, 0,None,None,"no_bracket", [])
    
    steps=[]
    status="max_iter"
    c_old=None
    for n in range(1,max_iter+1):
        
        c=(a+b)/2
        fc=f(c)
        if c_old is not None:
            steps.append(abs(c-c_old))
        if fc==0:
            status="converged"
            break
        if c_old is not None and steps[-1]<tol:
            status="converged"
            break
        if fa*fc<0:
            b=c
        else:
            a=c
            fa=fc
        c_old=c
    last_step=None
    if len(steps)>0:
        last_step=steps[-1]
    return (c,n,last_step,abs(fc),status,steps)

def false_position(f,a,b,tol=1e-9,max_iter=200):
    fa=f(a)
    fb=f(b)
    if fa==0:
        return(a, 0, None, 0.0, "converged", [])
    if fb==0:
        return(b, 0, None, 0.0, "converged", [])
    if fa*fb>0:
        return(None, 0, None, None, "no_bracket", [])

    steps=[]
    status="max_iter"
    c_old=None
    for n in range(1, max_iter + 1):
        if fb-fa==0:
            return (c_old, n - 1, None, None, "failed", steps)
        
        c=b-fb*(b-a)/(fb-fa)
        fc=f(c)
        if c_old is not None:
            steps.append(abs(c - c_old))
        if fc==0:
            status="converged"
            break
        if c_old is not None and steps[-1] < tol:
            status="converged"
            break
        if fa*fc<0:
            b=c
            fb=fc
        else:
            a=c
            fa=fc
        c_old=c

    last_step=None
    if len(steps)>0:
        last_step=steps[-1]
    return(c,n,last_step, abs(fc), status, steps)
