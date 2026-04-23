# Void — Postmortem

## What Went Well

**1. Scoping the idea correctly.**
I wanted to make something that was as simple as possible but still genuinely fun to play. The whole game is one verb — run. One threat — the void. One goal — survive. I didn't try to add 10 abilities or a complex upgrade system because that would've made the game harder to learn without making it more fun. Keeping the scope tight meant I actually finished something I'm proud of instead of having a half-built ambitious project.

**2. The game is actually fun.**
Despite being a small codebase with no sprites or external assets, the core loop works. It's simple to start playing, simple to learn, but difficult enough that every run still feels engaging. The darkness tracking you at 0.8x your speed means you can't just hold right and coast — you have to actively dodge obstacles and make decisions about when to grab coins versus when to just run. That balance landed in a good spot.

**3. Keeping the code minimal.**
When something felt too complex, I simplified it instead of patching around it. Obstacles went from rotated rectangles to circles. The darkness went from multiple layered math functions to two sine waves. The result is a codebase that's short, readable, and does what it needs to without extra bloat.

## What Went Wrong

**1. Player movement took three tries to get right.**
I started with traditional platformer physics — gravity pulling the player down, W to jump, A and D to move left and right. But for a game about fleeing sideways from darkness, that felt like an incomplete platformer. So I switched to full WASD free movement where you could go anywhere. That worked mechanically but felt too static — just a square sliding around a screen. The final version has each direction key point the player that way, so W+D together angles you at roughly 45 degrees and the square rotates to face its velocity. Each version felt almost-right but not quite, and getting from version one to version three took longer than it should have.

**2. Relying too much on the weekly example code.**
In the early stages I used a lot of the structure from the weekly examples provided in class. I learned that it's better to actually start coding your own thing, look at the examples for specific functions as reference, and then build it yourself — rather than using their architecture directly. When you copy the overall structure there are always small decisions baked in that might not fit your project, and you either miss them or have to rework them later. If I could do it again I'd use the example functions to speed up development but build my own architecture from the ground up.

**3. Pygame has no built-in collision physics.**
This was the weirdest part of working with pygame. You get `Rect.colliderect()` to check if two rectangles overlap, but there's zero actual physics response — no push-out, no velocity reflection, nothing. You have to write all of that from scratch. For circle obstacles I had to write my own distance check using `math.hypot`, calculate the overlap, and push the player out along the line between centers. It's not a ton of code, but it's the kind of thing you don't expect to have to build yourself until you're actually in it.

## What We Would Change

If I started over, I wouldn't use the weekly example architecture as my project's foundation. I'd look at the examples to understand specific techniques — how to set up a game loop, how to structure scenes, how `pygame.draw` works — and then build my own structure from scratch. Copying the overall architecture creates hidden assumptions that end up costing time when your game's needs don't perfectly match the example's design. I'd also start with free movement from day one instead of building platformer gravity and then ripping it out.

## Iteration Evidence

**Before:** The player used platformer-style physics. W was jump, A/D moved left and right, and gravity pulled the square down. The playable area was basically the bottom 20% of the screen — the player just ran along the ground and jumped over things.

**What felt wrong:** I playtested this and it felt like an incomplete platformer, not a game about escaping a void. The vertical constraint limited how players could dodge obstacles, and most of the screen was empty space the player couldn't reach.

**After:** Switched to full WASD free movement with directional rotation. The entire screen became the playfield instead of just the bottom strip. It felt more like you were piloting something — flying through obstacles instead of hopping over them. This also opened up way more creativity for obstacle placement since obstacles could now go anywhere on screen, not just along the ground. The change fundamentally improved how the game felt to play.
