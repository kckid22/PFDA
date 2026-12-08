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

def create_toolbar_buttons():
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
    action_buttons = {
        "eraser": pygame.Rect(334, 45, 64, 35),
        "minus": pygame.Rect(410, 45, 30, 35),
        "plus": pygame.Rect(448, 45, 30, 35),
        "clear": pygame.Rect(496, 45, 65, 30),
        "save": pygame.Rect(570, 45, 60, 30),
    }
    return color_buttons, action_buttons

def draw_toolbar(screen, font, color_buttons, action_buttons, state):
    for name, rect in color_buttons.items():
        pygame.draw.rect(screen, Colors[name], rect)
        is_selected = state["current_color"] == Colors[name]
        border_color = (255, 255, 255) if is_selected else (120, 120, 140)
        border_width = 3 if is_selected else 1
        pygame.draw.rect(screen, border_color, rect, border_width)

    button_specs = [
        ("eraser", 'Eraser', (70, 70, 90), 8),
        ("minus", "-", (70, 70, 90,), 11),
        ("plus", "+", (70, 70, 90), 9),
        ("clear", "Clear", (180, 50, 50), 14),
        ("save", "Save", (50, 150, 100), 14),
    ]
    for key, label, bg_color, x_offset in button_specs:
        rect = action_buttons[key]
        pygame.draw.rect(screen, bg_color, rect)
        screen.blit(font.render(label, True, (255, 255, 255)), (rect.x
        + x_offset, rect.y + 8))

    size_text = font.render(f"Size: {state['brush_size']}", 
    True, (20, 20, 30))
    screen.blit(size_text, (646, 54))

    if state["status_message"]:
        msg_surface = font.render(state["status_message"], True, (40, 40, 60))
        screen.blit(msg_surface, (715,54))


def main ():
    pygame.init()
    pygame.font.init()

    screen = pygame.display.set_mode((Width, Height))
    pygame.display.set_caption("Mouse Draw Window")

    canvas = pygame.Surface((Width, Height - Toolbar_Height))
    canvas.fill((255, 255, 255))

    state = {
        "drawing": False,
        "last_pos": None,
        "current_color": Colors["black"],
        "brush_size": 5,
        "status_message": "",
    }


    font = pygame.font.SysFont(None, 22)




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



        screen.fill((240, 240, 245))
        draw_toolbar(screen, font, color_buttons, action_buttons, state)
        screen.blit(canvas, (0, Toolbar_Height))


        pygame.display.flip()
        clock.tick(60) 

if __name__ == "__main__":
    main()