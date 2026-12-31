import pygame

pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

font = pygame.font.Font(None, 80)
button = pygame.Rect(470, 700, 60, 20)
door = pygame.Rect(850, 0, 20, 720)
goal = pygame.Rect(1100, 290, 20, 20)
goal_reached = False
player_pos = pygame.Vector2(100, 600)
history = [player_pos.copy()]
ghost_path = []

velocity_y = 0
gravity = 1500
on_ground = False
plateforms = [
    pygame.Rect(200, 580, 250, 20),
    pygame.Rect(550, 450, 250, 20),
    pygame.Rect(900, 320, 250, 20),
]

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
        if (old_y + 10 <= plateform.top
                and player_pos.y + 10 >= plateform.top
                and plateform.left <= player_pos.x <= plateform.right):
            player_pos.y = plateform.top - 10
            velocity_y = 0
            on_ground = True

        # hit head
        if (old_y - 10 >= plateform.bottom
                and player_pos.y - 10 <= plateform.bottom
                and plateform.left <= player_pos.x <= plateform.right):
            player_pos.y = plateform.bottom + 10
            velocity_y = 0

    # 5. button and door
    player_on = button.collidepoint(player_pos)
    ghost_on = ghost_path and button.collidepoint(ghost_path[-1])
    door_open = player_on or ghost_on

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

    if goal.collidepoint(player_pos):
        goal_reached = True

    # 7. draw
    screen.fill("black")
    for plateform in plateforms:
        pygame.draw.rect(screen, "green", plateform)
    if door_open:
        pygame.draw.rect(screen, "orange", button)
    else:
        pygame.draw.rect(screen, "yellow", button)
        pygame.draw.rect(screen, "blue", door)
    if ghost_path:
        pygame.draw.circle(screen, "gray", ghost_path[-1], 10)
    pygame.draw.circle(screen, "red", player_pos, 10)
    pygame.draw.rect(screen, "white", goal)
    text = font.render("Goal reached!", True, "white")
    if goal_reached:
        screen.blit(text, (500, 300))
    pygame.display.flip()
    dt = clock.tick(120) / 1000

pygame.quit()

if __name__ == "__main__":
    main()