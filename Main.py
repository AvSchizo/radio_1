import pygame
pygame.init()

from math import sin, cos, pi




window = pygame.display.set_mode((400, 300))
clock = pygame.time.Clock()

screen = pygame.Surface((4000, 3000))
ss = [ e/2 for e in screen.get_size()]



class wheel_leftClass():

	def __init__(self):

		self.rotation = pi/2
		self.frequency = 0
		self.radius = 300
		self.pos = [-ss[0]+750, -ss[1]+750]



	def draw(self, scrn):

		surf = pygame.Surface((self.radius * 2, self.radius * 2), pygame.SRCALPHA)
		pygame.draw.circle(surf, (255, 255, 180), (self.radius, self.radius), self.radius)
		pygame.draw.line(surf, "Black", [self.radius]*2, [self.radius+cos(self.rotation)*self.radius, self.radius-sin(self.rotation)*self.radius], 50)

		scrn.blit(surf, surf.get_rect(center=[ss[0]+self.pos[0], ss[1]-self.pos[1]]))





class wheel_rightClass():

	def __init__(self):

		self.rotation = pi/2
		self.frequency = 10
		self.radius = 300
		self.pos = [ss[0]-750, -ss[1]+750]



	def draw(self, scrn):

		surf = pygame.Surface((self.radius * 2, self.radius * 2), pygame.SRCALPHA)
		pygame.draw.circle(surf, (255, 255, 180), (self.radius, self.radius), self.radius)
		pygame.draw.line(surf, "Black", [self.radius]*2, [self.radius+cos(self.rotation)*self.radius, self.radius-sin(self.rotation)*self.radius], 50)

		scrn.blit(surf, surf.get_rect(center=[ss[0]+self.pos[0], ss[1]-self.pos[1]]))





wheel_left = wheel_leftClass()
wheel_right = wheel_rightClass()



view_back = pygame.Surface([2500, 500])
view_back.fill("#ffffef")





font = pygame.font.Font(None, 350)





shizpressed = {
	"left": 0,
	"right": 0,
	"up": 0,
	"down": 0,
}




while True:

	for event in pygame.event.get():

		if event.type == pygame.QUIT or event.type == pygame.KEYDOWN and event.key == pygame.K_q:
			quit()





	keyspressed = pygame.key.get_pressed()
	


	fastWheel_left = 1 + keyspressed[pygame.K_LSHIFT]*9
	fastWheel_right = 1 + keyspressed[pygame.K_LCTRL]*2


	# left wheel
	if keyspressed[pygame.K_LEFT]:
		shizpressed["left"] += 1
	else:
		shizpressed["left"] = 0

	if keyspressed[pygame.K_RIGHT]:
		shizpressed["right"] += 1
	else:
		shizpressed["right"] = 0
	#

	# right wheel
	if keyspressed[pygame.K_UP]:
		shizpressed["up"] += 1
	else:
		shizpressed["up"] = 0

	if keyspressed[pygame.K_DOWN]:
		shizpressed["down"] += 1
	else:
		shizpressed["down"] = 0
	#


	# left wheel

	if (shizpressed["left"] == 1 or shizpressed["left"]%2 == 0 and shizpressed["left"] > 10) and wheel_left.frequency >= .1*fastWheel_left:
		wheel_left.frequency -= .1*fastWheel_left

	if shizpressed["right"] == 1 or shizpressed["right"]%2 == 0 and shizpressed["right"] > 10:
		wheel_left.frequency += .1*fastWheel_left
	# left wheel

	# right wheel
	if shizpressed["up"] == 1 or shizpressed["up"]%2 == 0 and shizpressed["up"] > 10:
		wheel_right.frequency += .1*fastWheel_right

	if shizpressed["down"] == 1 or shizpressed["down"]%2 == 0 and shizpressed["down"] > 10:
		wheel_right.frequency -= .1*fastWheel_right
	# right wheel



	wheel_left.rotation = -wheel_left.frequency + pi/2
	wheel_right.rotation = pi/2 + (-2)*(wheel_right.frequency - 10)





	screen.fill("blue")



	wheel_left.draw(screen)
	wheel_right.draw(screen)


	screen.blit(view_back, view_back.get_rect(center=[ss[0], ss[1]-500]))

	frequencyText = font.render(str(round(wheel_right.frequency, 1)), True, "black")
	screen.blit(frequencyText, frequencyText.get_rect(center=[ss[0], ss[1]-500]))





	scaledScreen = pygame.transform.scale(screen, window.get_size())
	window.blit(scaledScreen, scaledScreen.get_rect(center=[window.get_width()/2, window.get_height()/2]))
	pygame.display.update()

	clock.tick(30)