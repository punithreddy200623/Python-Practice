def pangram(punith):
    letters = {'a','b','c','d','e','f','g','h','i','j','k','l','n','m','o','p','q','r','s','t','u','v','w','x','y','z'}
    punith = set(punith)
    return punith >= letters
print(pangram('poiuytrewqasdfghjklzxcvbnm'))