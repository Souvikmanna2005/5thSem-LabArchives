#AND GATE USING ADALINE
X=[[1,1],[1,-1],[-1,1],[-1,-1]]
T=[1,-1,-1,-1]
w1=0.1
w2=0.1
b=0.1
alpha=0.1
threshold=2

epoch=0
while True:
    epoch+=1
    total_error=0
    print('\n===================')
    print('Epoch:',epoch)
    print('=====================')

    for i in range(len(X)):
        x1,x2=X[i]
        target=T[i]
        yin=w1*x1+w2*x2+b
        error=target-yin
        squared_error=error**2
        total_error+=squared_error
        w1=w1+alpha*error*x1
        w2=w2+alpha*error*x2
        b=b+alpha*error

        print('\nInput: ',x1,x2)
        print('Yin:',round(yin,4))
        print('Error:',round(squared_error,4))
        print('w1:',round(w1,4))
        print('w2:',round(w2,4))
        print('Bias:',round(b,4))
    print('\nTotal LSE:',round(total_error,4))
    print('=========================')
    if total_error<threshold:
        print('Stopping Condition Satisfied')
        break
print('\nFinal Weights')
print('w1=',round(w1,4))
print('w2=',round(w2,4))
print('Bias=',round(b,4))

print('\nAND Gate Output')
for x in X:
    yin=w1*x[0]+w2*x[1]+b
    output=1 if yin>=0 else -1
    print(x,'=',output)