#KSOM IMPLEMENTATION
x = [
    [1,0,1,0],
    [1,0,0,0],
    [1,1,1,1],
    [0,1,1,0]
]
w1=[0.3,0.5,0.7,0.2]
w2=[0.6,0.5,0.4,0.2]
alpha=0.6

for iteration in range(1,1000):
    print('\n===========================')
    print('Iteration',iteration)
    print('=============================')
    old_w1=w1.copy()
    old_w2=w2.copy()

    for n in range(4):
        x_curr=x[n]
        
        #Calculate distance from w1
        d1=0
        for i in range(4):
            d1+=(x_curr[i]-w1[i])**2
        #Calculate distance from w2
        d2=0
        for i in range(4):
            d2+=(x_curr[i]-w2[i])**2

        print('\nX'+str(n+1),'=',x_curr)
        print('d1=',round(d1,6))
        print('d2=',round(d2,6))

        #Select winner
        if d1<d2:
            print('Winner = w1')
            #Update w1
            for i in range(4):
                w1[i]=w1[i]+alpha*(x_curr[i]-w1[i])
            print('Updated w1=',[round(v,6) for v in w1])
            print('w2=',[round(v,6) for v in w2])
        else:
            print('Winner = w2')
            #Update w2
            for i in range(4):
                w2[i]=w2[i]+alpha*(x_curr[i]-w2[i])
            print('w1=',[round(v,6) for v in w1])
            print('Updated w2=',[round(v,6) for v in w2])
    print('\nFinal Weights of Iteration',iteration)
    print('w1=',[round(v,6) for v in w1])
    print('w2=',[round(v,6) for v in w2])

    #Check Convergence
    if([round(v,3) for v in w1]==
       [round(v,3) for v in old_w1] and
       [round(v,3) for v in w2]==
       [round (v,3) for v in old_w2]):

        print('\nWeights Unchanged:')
        print('Converged at iteration ', iteration)
        break