# ANGM2305-Fall-2026-W1-final-project-DaneNguyen: Whack A Mole

## Demo
Demo Video: <https://youtu.be/jwgxeK82kGQ>

## GitHub Repository
GitHub Repo: <https://github.com/arnoastra/ANGM2305-Fall-2026-W1-final-project-DaneNguyen>

## Description
For this project I wanted to recreate a classic arcade game using Python and Pygame this is my attempt at Whack A Mole. I had a few main goals I wanted to accomplish:
1. Create a functioning game where moles randomly appear and disappear.
2. Implement different types of moles that give or deduct points.
3. Create my own visual assets and implement them into the game.
4. Create a start menu, countdown timer, scoring system, and a Game Over screen.
5. Implement sound effects and background music.

I chose this project because I wanted to gain more experience in different areas of game development, especially implementing sound, as sound is my main focus here at UTD. Though there is a Sounds for Games class we unfortunately don't have a class focused on middleware. I also wanted to challenge myself by combining my artistic skills with the programming knowledge I gained throughout this course.

## Breakdown of the files in the src folder
The project.py file runs the whole program on its own, it loads the image and sound assets, generates the holes, randomly spawns moles, detects mouse inputs, calculates scores, plays sounds, and displays different game screens.


## Big things I learned during this project
- **Importing Sound and Music** -- My absolute favorite part! This was the most interesting to learn with Pygame's Mixer. It was fun to give each mole a distinct sound so players could get both a visual and auditory feedback.  
- **Getting mouse inputs in Pygame** -- I learned how to use mouse positions and collision rectangles in to determine if the player successfully hit a mole. I also had to prevent the player from gaining points multiple times from hitting the same mole.
- **How to import images and use them** -- I made my own images! One challenge I had was figuring out the correct positioning and layering of the moles and holes.
- **Game States** -— I learned how to use Boolean variables and conditional statements to switch between the Start Menu, gameplay, and Game Over screen. I also learned how to reset the game's variables without having to close and reopen the program.
- **Randomization** -— I learned how to use the random library to determine which hole a mole appears in, what type of mole appears, and how long it stays visible. I also learned how to use weighted probabilities to make certain mole types appear more frequently than others.

## Main Resources & Credits
- My wonderful bestfriend, Alec Sanchez, who happens to be a software engineer. He kept my moral up, helped me organize my code and gave me feedback when I finally swallowed my pride to ask for help.
- Tech With Tim and his Pygame Tutorial - Creating Space Invaders video <https://www.youtube.com/watch?v=Q-__8Xw9KTM>. Gave me good insight on Pygames and basic game design principles.
- Suguru Chhaya and his Python Pygame tutorial on Mogura Tataki <https://www.youtube.com/@suguruchhaya3194> Helped me a lot with his demonstration on his take on Whack A Mole.
- KPC-Japan <https://www.youtube.com/@KPC-japan> Gave me insight on different games I could do for Python.
- DaFluffyPotato and his Mouse Input & Menu -Pygame Tutorial <https://www.youtube.com/watch?v=vhNiwvUv4Jw&list=PLX5fBCkxJmm1fPSqgn9gyR3qih8yYLvMj&index=28> <https://www.youtube.com/watch?v=0RryiSjpJn0&list=PLX5fBCkxJmm1fPSqgn9gyR3qih8yYLvMj&index=15> Gave me insight on Mouse Input and Menus for Pygame.
- Max Rohowsky and his Pygame tutorial for adding music and sfx <https://www.youtube.com/watch?v=iIb_xOs2a_E> Helped me connect my sound effects to my moles.
- Coding With Russ and his Get Started in Pygame video <https://www.youtube.com/watch?v=y9VG3Pztok8> Instead of watching one youtube channel I liked to watch a couple to further concrete the information as their teaching styles are different. 
- <https://www.pygame.org/docs/> I had YouTube and the Pygame documentation page up at all times while working on my project. Before this project I never had experience using Pygame before.
- Mole Sound Effect by <a href="https://pixabay.com/users/liecio-3298866/?utm_source=link-attribution&utm_medium=referral&utm_campaign=music&utm_content=190037">LIECIO</a> from <a href="https://pixabay.com//?utm_source=link-attribution&utm_medium=referral&utm_campaign=music&utm_content=190037">Pixabay</a>
- Good Mole Sound Effect by <a href="https://pixabay.com/users/liecio-3298866/?utm_source=link-attribution&utm_medium=referral&utm_campaign=music&utm_content=190035">LIECIO</a> from <a href="https://pixabay.com/sound-effects//?utm_source=link-attribution&utm_medium=referral&utm_campaign=music&utm_content=190035">Pixabay</a>
- Bad Mole Sound Effect by <a href="https://pixabay.com/users/lesiakower-25701529/?utm_source=link-attribution&utm_medium=referral&utm_campaign=music&utm_content=437420">Lesiakower</a> from <a href="https://pixabay.com/sound-effects//?utm_source=link-attribution&utm_medium=referral&utm_campaign=music&utm_content=437420">Pixabay</a>
- Music by <a href="https://pixabay.com/users/maksymmalko-46459014/?utm_source=link-attribution&utm_medium=referral&utm_campaign=music&utm_content=532611">Maksym Malko</a> from <a href="https://pixabay.com/sound-effects//?utm_source=link-attribution&utm_medium=referral&utm_campaign=music&utm_content=532611">Pixabay</a>

## What I would do if I had more time
There were several features in my original proposal and additional ideas that I wanted to implement, but due to time constraints and having other final projects to complete, I decided to prioritize making a functioning and playable game. Here are the things I would do in the future if I ever come back to this project:
- **Pause Menu** -- I wanted to learn how to implement a pause menu so I could incorporate that into future projects.
- **Animation** -- I think it would be cool for the moles to have an animation coming in and out of the holes. I would have liked to make the mallet have a swing animation too.
- **Level Difficulty** -- Give the user the ability to choose from different levels of the game whether they want it to be harder or easier.
- **Better Art** -- I would have loved to spend more time rendering my sprites and making them look a lot nicer. I would have also liked to create a background, art for my font, art for the UI, and other elements. With those elements I could add more sound design.
- **Making my own music and sound effects** -- It'd be fun to create my own songs to fit the game. I could make a song for the start menu, during the game, and during game over. I like doing foley too. It would have been fun to go to the recording studio and record talent as well as record sound effects and ambience.