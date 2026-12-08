import sys
import pygame

pygame.init()
pygame.font.init()

Width, Height = 900, 700
Toolbar_Height = 120


Colors = {
    "red": (230, 57, 70),
    "orange": (247, 127, 0),
    "yellow": (252, 191, 73),
    "green": (42, 157, 143),
    "blue": (0, 150, 199),
    "purple": (157, 78, 221),
    "black": (20, 20, 20),
    "white": (255, 255, 255), 
}

def main ():
    pygame.init()
    pygame.font.init()

    screen = pygame.display.set_mode((Width, Height))
    pygame.display.set_caption("Mouse Draw Window")

    canvas = pygame.Surface((Width, Height - Toolbar_Height))
    canvas.fill((255, 255, 255))

    drawing = False
    last_pos = None
    current_color = Colors["black"]
    brush_size = 5

    font = pygame.font.SysFont(None, 22)

    color_buttons = {
        "red": pygame.Rect(20, 45, 30, 30),
        "orange": pygame.Rect(58, 45, 30, 30),
        "yellow": pygame.Rect(96, 45, 30, 30),
        "green": pygame.Rect(134, 45, 30, 30),
        "blue": pygame.Rect(172, 45, 30, 30),
        "purple": pygame.Rect(210, 45, 30, 30),
        "black": pygame.Rect(248, 45, 30, 30),
        "white": pygame.Rect(286, 45, 30, 30),
    }

    eraser_button = pygame.Rect(334, 45, 64, 35)
    minus_button = pygame.Rect(410, 45, 30, 35)
    plus_button = pygame.Rect(448, 45, 30, 35)
    clear_button = pygame.Rect(496, 45, 65, 30)
    save_button = pygame.Rect(570, 45, 60, 30)
    status_message = ""

    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.pos[1] >= Toolbar_Height:
                    drawing = True
                    canvas_pos = (event.pos[0], event.pos[1] - Toolbar_Height)
                    last_pos = canvas_pos
                    status_message = ""
                else: 
                    drawing = False
                    last_pos = None
                    for name, rect in color_buttons.items():
                        if rect.collidepoint(event.pos):
                            current_color = Colors[name]

                    if eraser_button.collidepoint(event.pos):
                        current_color = Colors["white"]
                    elif minus_button.collidepoint(event.pos):
                        brush_size = max(2, brush_size -2)
                    elif plus_button.collidepoint(event.pos):
                        brush_size = min(40, brush_size + 2)
                    elif clear_button.collidepoint(event.pos): 
                        canvas.fill((255, 255, 255))
                        status_message = "Cleared!"
                    elif save_button.collidepoint(event.pos):
                        pygame.image.save(canvas, "my_drawing.png")
                        status_message = "Saved PNG!"

            elif event.type == pygame.MOUSEBUTTONUP:
                drawing = False
                last_pos = None

            elif event.type == pygame.MOUSEMOTION and drawing:
                if event.pos[1] >= Toolbar_Height:
                    canvas_pos = (event.pos[0], event.pos[1] - Toolbar_Height)
                    if last_pos:
                        pygame.draw.line(canvas, current_color, last_pos, canvas_pos,
                    brush_size) 
                    last_pos = canvas_pos
                else: 
                    last_pos = None

        screen.fill((240, 240, 245))

        for name, rect in color_buttons.items():
            pygame.draw.rect(screen, Colors[name], rect)
            border_color = (255, 255, 255) if current_color == Colors[name] else (120, 120, 140)
            border_width = 3 if current_color == Colors[name] else 1
            pygame.draw.rect(screen, border_color, rect, border_width)

        pygame.draw.rect(screen, (70, 70, 90), eraser_button)
        screen.blit(font.render("Eraser", True, (255, 255, 255)), (eraser_button.x
        + 8, eraser_button.y + 8))
    
        pygame.draw.rect(screen, (70, 70, 90), minus_button)
        screen.blit(font.render("-", True, (255, 255, 255)), (minus_button.x
        + 11, minus_button.y +8))

        pygame.draw.rect(screen, (70, 70, 90), plus_button)
        screen.blit(font.render("+", True, (255, 255, 255)), (plus_button.x
        + 9, plus_button.y +8))

        pygame.draw.rect(screen, (180, 50, 50), clear_button)
        screen.blit(font.render("Clear", True, (255, 255, 255)), (clear_button.x 
        + 14, clear_button.y + 8))

        pygame.draw.rect(screen, (50, 150, 100), save_button)
        screen.blit(font.render("Save", True, (255, 255, 255)), (save_button.x 
        + 14, save_button.y + 8))

        size_text = font.render(f"Size: {brush_size}", True, (20, 20, 30))
        screen.blit(size_text, (646, 54))

        if status_message:
            msg_surface = font.render(status_message, True, (40,40, 60))
            screen.blit(msg_surface, (715, 54))

        screen.blit(canvas, (0, Toolbar_Height))

        pygame.display.flip()
        clock.tick(60) 

if __name__ == "__main__":
    main()