from recommender import recommend

print("Test 1: Budget 500")
print(recommend(budget=500))

print("Test 2: Photography under 1200")
print(recommend(budget=1200, purpose="photography"))

print("Test 3: Business use")
print(recommend(purpose="business"))
