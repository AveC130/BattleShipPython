<h1> Plan for the game and the steps </h1>

1. Ship tracker | COMPLETED
   - Keep track of ship (If sunken or not)

2. Add setting for developer mode | [NOT FINISHED] + [NOT STARTED] - No One
   - Add numbers and limit for ships for testing purposes

3. Score Board | [NOT FINISHED] + [NOT STARTED] - No one
   - Add a score board to keep track of ship sunken.
  
4. Change Dev Mode into Sandbox mode
   - Ask user of how many ships that want to play with
   - If they want to see ship (or etc) they will need password

5. Put password key (hash and decoding key) in another file
 
Twist - Friendly, points, mines
     
#Documentation from python
"""
step 1: select random position on the table (random.randint)
step 2: figure out where free spaces are at one by one (up, down, left, right)
step 3: out of all choices (up, down, left, right) that are free, select one at random (random.randint)
step 4: place ship in that position (0 gets turned into 1)
step 5: repeat steps 1-4 for each ship (ship1, ship2, ship3)
"""
