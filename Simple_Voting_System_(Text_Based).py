'''PROJECT : Simple_Voting_System_Text_Based'''
'''
1. Show names of candidates.
2. Input Votes From User As Well As Their Names.
3. Should be Above Age Of Consent(18+).
4. One User =  One Vote.
5. Declare Winner At The End when loop is ended 
'''

candidates = {
              "Imran Khan"        : 0,
              "Sehbaz Sharif"     : 0, 
              "Maryam Nawaz"      : 0,
              "Asif Zardari"      : 0,
              "Asim Munir"        : 0,
              }

already_voted = {}

while True:
    print("==========================================")
    print("     <<< Welcome to Votting System >>> ")
    print("==========================================")
    print("  <<< Select Your Beloved Candidate ❤️ >>>")
    print("==========================================")
    
    # print all candidate
    for candidate in candidates:
        print(candidate.title())
    
    # ask for name
    name = input("Enter Your Name (Or Type 'Exit') : ")
    if name.lower() == "exit":
        break
    print(" ")
    
    #if you already voted 
    if name in already_voted:
        print("⚠️ You have already voted! One person = One vote.")
    print(" ")


    # ask for age
    age = int(input("Enter Your Age (Must Be 18+) 🔞 : "))
    if age < 18:
        print("You're under-age So You Can't Vote ❌")
        continue
    print(" ")


    #ask your vote
    vote = input("Vote Your Beloved Candidate ❤️ : ").title() 
   
    # if candidate not in list
    if vote not in candidates:
        print("❌ The candidate you're looking for is not in list ")
        continue
    
    # if in list
    if vote in candidates:
        candidates[vote] += 1 
        already_voted[name] = vote
        print(" ✅ Vote successfully cast")
    
    else:
        print("❌ Invalid candidate name")       
   
    print(" ")
    print("==========================================")    
    print("              << Results >> ")              
    print("==========================================")
    print(" ")

    for name,count in candidates.items():
        print(f"{name} has got {count} votes 🗳️ ")

print(" ")
print("==========================================")    
print("              << WINNER >> ")              
print("==========================================")
print(" ")
winner = []
max_voted = max(candidates.values())
for name,count in candidates.items():
    if count == max_voted:
        winner.append(name)
    
if len(winner) == 1:
    print(f"🏆 Winner is --> {winner}")    
else:
     print("🤝 It's a Tie Between : ")
     for w in winner:
        print(w)    
print(" ")