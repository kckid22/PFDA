import sys
import pygame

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

def handle_toolbar_click(pos, color_buttons, action_buttons, canvas, state):
    for name, rect in color_buttons.items():
        if rect.collidepoint(pos):
            state["current_color"] = Colors[name]

    if action_buttons["eraser"].collidepoint(pos):
        state["current_color"] = Colors["white"]
    elif action_buttons["minus"].collidepoint(pos):
        state["brush_size"] = max(2, state["brush_size"] -2)
    elif action_buttons["plus"].collidepoint(pos):
        state["brush_size"] = min(40, state["brush_size"] + 2)
    elif action_buttons["clear"].collidepoint(pos): 
        canvas.fill((255, 255, 255))
        state["status_message"] = "Cleared!"
    elif action_buttons["save"].collidepoint(pos):
        pygame.image.save(canvas, "my_drawing.png")
        state["status_message"] = "Saved PNG!"

def draw_stroke(canvas, canvas_pos, state):
    if state["last_pos"]:
        pygame.draw.line(
            canvas,
            state["current_color"],
            state["last_pos"],
            canvas_pos,
            state["brush_size"],
        )
    state["last_pos"] = canvas_pos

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

    font = pygame.font.SysFont(None, 22)
    color_buttons, action_buttons = create_toolbar_buttons()
    clock = pygame.time.Clock()

    state = {
        "drawing": False,
        "last_pos": None,
        "current_color": Colors["black"],
        "brush_size": 5,
        "status_message": "",
    }

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.pos[1] >= Toolbar_Height:
                    state["drawing"] = True
                    canvas_pos = (event.pos[0], event.pos[1] - Toolbar_Height)
                    state["last_pos"] = canvas_pos
                    state["status_message"] = ""
                else: 
                    state["drawing"] = False
                    state["last_pos"] = None
                    handle_toolbar_click(event.pos, color_buttons, action_buttons, canvas, state)

                
            elif event.type == pygame.MOUSEBUTTONUP:
                state["drawing"] = False
                state["last_pos"] = None

            elif event.type == pygame.MOUSEMOTION and state["drawing"]:
                if event.pos[1] >= Toolbar_Height:
                    canvas_pos = (event.pos[0], event.pos[1] - Toolbar_Height)
                    draw_stroke(canvas, canvas_pos, state)
                else: 
                    state["last_pos"] = None

        screen.fill((240, 240, 245))
        draw_toolbar(screen, font, color_buttons, action_buttons, state)
        screen.blit(canvas, (0, Toolbar_Height))


        pygame.display.flip()
        clock.tick(60) 

if __name__ == "__main__":
    main()