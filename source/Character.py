import pygame

class Character:
    def __init__(self, spritesheet, frame_width, frame_height, num_frames, pos=(0, 0), fps=10):
        self.spritesheet = spritesheet
        self.frame_width = frame_width
        self.frame_height = frame_height
        self.num_frames = num_frames
        self.pos = pos
        self.fps = fps
        self.current_frame = 0
        self.last_update = pygame.time.get_ticks()
        self.frame_duration = 1000 // fps

        # Extract frames from spritesheet
        self.frames = []
        for i in range(num_frames):
            frame = spritesheet.subsurface(
                (i * frame_width, 0, frame_width, frame_height)
            )
            self.frames.append(frame)

    def animate(self):
        now = pygame.time.get_ticks()
        if now - self.last_update > self.frame_duration:
            self.last_update = now
            self.current_frame = (self.current_frame + 1) % self.num_frames

    def draw(self, surface):
        surface.blit(self.frames[self.current_frame], self.pos)