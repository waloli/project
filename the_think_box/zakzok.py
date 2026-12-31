import pygame

def lands_on(o_y,n_y,x,plateform):
    return (o_y + 10 <= plateform.top
            and n_y + 10 >= plateform.top
            and plateform.left <= x <= plateform.right)

def hits_head(o_y,n_y,x,plateform):
    return (o_y - 10 >= plateform.bottom
            and n_y - 10 <= plateform.bottom
            and plateform.left <= x <= plateform.right)

def is_pressed(button,player_pos, ghost_path):
    if button.collidepoint(player_pos):
        return True
    if ghost_path and button.collidepoint(ghost_path[-1]):
        return True
    return False

def load_level(filename):
    level = {"platforms": []}
    with open(filename) as file:
        for line in file:
            parts = line.split()
            name = parts[0]
            numbers = [int(x) for x in parts[1:]]
            if name == "platform":
                level["platforms"].append(pygame.Rect(numbers))
            elif name == "player":
                level["player"] = pygame.Rect(numbers)
            else:
                level[name] = pygame.Rect(numbers)
    return level
