import cv2
from hand_tracking import HandDetector
from snake_game import SnakeGame
import pygame

cap = cv2.VideoCapture(0)
detector = HandDetector()
game = SnakeGame()

running = True

while running:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    img = detector.find_hand(img)

    direction = detector.get_finger_direction()
    if direction:
        game.next_direction = direction  # immediate response

    hand_count = detector.get_hand_count()

    game.move()
    game.draw()

    cv2.imshow("Hand Control", img)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game.game_over:
                game.reset()
            elif event.key == pygame.K_ESCAPE:
                running = False

    if hand_count == 2:
        game.clock.tick(15)  # speed boost
    else:
        game.clock.tick(game.speed)

cap.release()
cv2.destroyAllWindows()
pygame.quit()
