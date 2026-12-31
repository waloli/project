import pygame


def lands_on(old_y, new_y, x, plateform):
    return (old_y + 10 <= plateform.top
            and new_y + 10 >= plateform.top
            and plateform.left <= x <= plateform.right)


def hits_head(old_y, new_y, x, plateform):
    return (old_y - 10 >= plateform.bottom
            and new_y - 10 <= plateform.bottom
            and plateform.left <= x <= plateform.right)


def is_pressed(button, player_pos, ghost_path):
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
            numbers = [int(n) for n in parts[1:]]
            if name == "platform":
                level["platforms"].append(pygame.Rect(numbers))
            elif name == "player":
                level["player"] = pygame.Vector2(numbers)
            else:
                level[name] = pygame.Rect(numbers)
    return level


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True
    dt = 0

    level = load_level("level1.txt")
    button = level["button"]
    door = level["door"]
    goal = level["goal"]
    player_pos = level["player"]
    plateforms = level["platforms"]

    goal_reached = False
    font = pygame.font.Font(None, 80)

    history = [player_pos.copy()]
    ghost_path = []

    velocity_y = 0
    gravity = 1500
    on_ground = False

    while running:
        # 1. events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                ghost_path = []
        keys = pygame.key.get_pressed()

        # 2. jump
        if keys[pygame.K_SPACE] and on_ground:
            velocity_y = -700

        # 3. move
        old_x = player_pos.x
        old_y = player_pos.y
        velocity_y += gravity * dt
        player_pos.y += velocity_y * dt
        if keys[pygame.K_q]:
            player_pos.x -= 300 * dt
        if keys[pygame.K_d]:
            player_pos.x += 300 * dt

        # 4. checks
        on_ground = False
        if player_pos.x < 10:
            player_pos.x = 10
        if player_pos.x > 1270:
            player_pos.x = 1270
        if player_pos.y < 10:
            player_pos.y = 10
            velocity_y = 0
        if player_pos.y > 710:
            player_pos.y = 710
            velocity_y = 0
            on_ground = True

        for plateform in plateforms:
            # land on top
            if lands_on(old_y, player_pos.y, player_pos.x, plateform):
                player_pos.y = plateform.top - 10
                velocity_y = 0
                on_ground = True

            # hit head
            if hits_head(old_y, player_pos.y, player_pos.x, plateform):
                player_pos.y = plateform.bottom + 10
                velocity_y = 0

        # 5. button and door
        door_open = is_pressed(button, player_pos, ghost_path)

        if not door_open:
            # coming from the left
            if old_x + 10 <= door.left and player_pos.x + 10 > door.left:
                player_pos.x = door.left - 10
            # coming from the right
            if old_x - 10 >= door.right and player_pos.x - 10 < door.right:
                player_pos.x = door.right + 10

        # 6. rewind and ghost
        if keys[pygame.K_r]:
            if len(history) > 1:
                ghost_path.append(history.pop())
            player_pos = history[-1].copy()
            velocity_y = 0
            on_ground = False
        else:
            history.append(player_pos.copy())
            if len(ghost_path) > 1:
                ghost_path.pop()

        # 7. goal
        if goal.collidepoint(player_pos):
            goal_reached = True

        # 8. draw
        screen.fill("black")
        for plateform in plateforms:
            pygame.draw.rect(screen, "green", plateform)
        if door_open:
            pygame.draw.rect(screen, "orange", button)
        else:
            pygame.draw.rect(screen, "yellow", button)
            pygame.draw.rect(screen, "blue", door)
        pygame.draw.rect(screen, "white", goal)
        if ghost_path:
            pygame.draw.circle(screen, "gray", ghost_path[-1], 10)
        pygame.draw.circle(screen, "red", player_pos, 10)
        if goal_reached:
            text = font.render("You win!", True, "white")
            screen.blit(text, (520, 100))
        pygame.display.flip()
        dt = clock.tick(120) / 1000

    pygame.quit()


if __name__ == "__main__":
    main()
