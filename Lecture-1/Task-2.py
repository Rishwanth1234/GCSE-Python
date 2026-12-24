# sample input: 
# Friend-1: Alex 
# Friend-2: Bob 
# Friend-3: Charlie 

friend_1="Alex"
friend_2="Bob"
friend_3="Charlie"

# sample output: 
# Alex met Bob at a Circus. 
# Bob took Alex to meet Charlie. 
# # Alex, Bob and Charlie they all went to zoo.

output=f"""
{friend_1} met {friend_2} at a Circus
{friend_2} took {friend_1} to meet {friend_3}
{friend_1},{friend_2} and {friend_3} they all went to the zoo
"""
print(output)