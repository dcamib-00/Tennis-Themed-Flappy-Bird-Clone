Dev log for Flappy Bird

12-2-26
Update 1:
1. Got sprites on screen
2. Added gravity 
3. Created window
4. Created files/folders

Problems:
1. When trying to add jumping the variables were all off causing the player to fly out the screen - played around with it until the variables were just right 

12-4-26
Update 2:
1. Added jumping
2. Got the pipes to draw on the screen to scale

Problems:
1. Program was a mess and all my classes/functions were stuffed into two files - I retyped and organized everything into separate files

12-5-26
Update 3:
1. Got the pipe sprite to flip creating a bottom and top sprite 
2. Created pipe framework; pipes were now moving with varying pipe heights; player never actually moves other than moving up and down  
3. Added pipe collisions 
4. Downloaded a new sprite for the pipes

Problems:
1. Pipes lacked variability making the game too predictable - created a greater range of heights
2. The player was colliding with the pipe despite not touching it because the rect was colliding not the image - used image mask so detection was based on the pipe sprite
3. Getting the pipe settings right so everything fit in the screen
4. Recycling the pipes (so I didn’t have to create a new one every time one went off screen) - created a condition so when a pipe and its top pipe crosses a certain point it (based on a calculation from the position of the second pair of pipes) teleports back in front of the player

12-7-26
Update 4:
1. Created “flags” or “markers” to detect when the player crosses a pipe
2. Created point framework; when player crosses pipe +1 point
3. Added text in the middle to display points
4. Adjusted pipe settings to make it more enjoyable 

Problems: 
1. Figuring out how to create point detection required a lot more creativity and problem solving 
2. Centering the marker - just added a number to its x value to put it in the center of a pipe
3. Moving the marker along with its pipe - same method as with pipe recycling 

12-14-26
Update 6:
1. Added a border for the floor and ceiling 

12-16-26
Update 7:
1. Added a save and load system
2. Added high scores to the save system
3. Added a text displaying your high score 
4. Changed player settings to feel more “heavy” (lowered gravity constant, increased max velocity, lowered jump power)
5. Moved pipes out of start frame 
6. Allowed player to go past the ceiling 
7. Turned the markers invisible (were originally red for debugging purposes)
8. Changed pipe settings for more accuracy 
9. Added player rotation based on velocity

Problems:
1. Learning how to make the save system was complicated - did a lot of research 
2. Save file was sitting with all the regular python files - made the program create a save folder for the save file to stay in
3. Figuring out the right settings for the best feel took a lot of trial and error
12-17-26
Update 8:
1. Brainstorming art ideas 
2. Fixed settings again
3. Created first tennis ball sprite design 
4. Created final player sprite design
5. Created flapping animation and implemented it (works like a flip book)
6. Started testing pipe sprite sizes

Problems:
1. I didn’t like the art style for the first demo design
2. Animation was not working due to the rotation script resetting the image back to the original every rotation - created a variable that tracks the current image

12-18-26
Update 9:
1. Drew background 
2. Drew clay courts
3. Drew ball cans
4. Implemented scrolling background 
5. Implemented scrolling floor

Problems:
1. Drawing straight lines was difficult - used a shortcut
2. Invisible pixels causing hit detection- made hitbox smaller

12-20-26
Update 10:
1. Added jump sound
2. Added point sound
3. Added background music

Problems:
1. Certain sounds had to be in .wav- temporary sounds - death sound
2. It was difficult to find free online sounds
3. I don’t have time to work on the project because I am on vacation in another country with limited access to outlets without an adapter, as well as being constantly on the move

12-24-26
Update 11:
1. Fixed background 
2. Added death sound

Problems:
1. Death sound kept repeating because the function for playing it kept looping because there was no if statement to stop it - added if statement

12-29-26
Update 12:
1. Adjusted player settings again
2. Added tutorial text
3. Added a draw function to the game script for more readability 
4. Organized some variables

12-31-26
Update 13:
1. Set up GitHub account
2. Set up GitHub repository 
3. Uploaded files
4. Reorganized files
5. Created a README file
6. Created a requirements file
7. Created a small gif to showcase the game
8. Uploaded gif 

Problems:
1. It was difficult to navigate GitHub - I watched a tutorial 
2. I messed up the GitHub files by accidentally duplicating everything when I updated the game - I deleted the folder in GitHub and re-uploaded it
