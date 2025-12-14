import pygame
import board
import game_view
"This is a game desinged by coyote in December,2025"
"This is the file in the Rename"


class TetrisGame():
    def __init__(self):
        self.running=True
        self.board_view=game_view.BoardView()
        self.board_state=board.BoardState(6,13)
        self.block_state=board.BlockState(self.board_state)
        self.faller_time=10
        self.game_over=False
        self.animation_step=0
        

    def run(self)->None:
         pygame.init()
         pygame.mixer.init()
         pygame.font.init()
         clock=pygame.time.Clock()
         self._resize_surface((500,1000))
         w,h=self.load_image()
         self.load_music()
         self.load_font()
         self.played_game_over=False

         while self.running:
              clock.tick(60)
              self.handle_events()
              if not self.game_over:
                  if self.faller_time!=0:
                      self.faller_time-=1
                  else:
                      self.time_pass()
                      self.faller_time=8
              self.redraw(w,h)
          
         pygame.quit()

    def handle_events(self)->None:
        if not self.board_state.active_faller and not self.game_over:
             self.block_state.create_random()
             self.played_land_sound=False

        for event in pygame.event.get():
               if event.type==pygame.QUIT:
                    self.running=False
               elif event.type==pygame.VIDEORESIZE:
                    self._resize_surface(event.size)
                    self.load_image()
               elif event.type == pygame.KEYDOWN:
                   if self.game_over:
                        self.restart()
                   if self.board_state.active_faller:
                       if event.key==pygame.K_SPACE:
                            self.board_state.faller.rotate_faller()
                       if event.key==pygame.K_LEFT:
                            self.board_state.change_faller_column(False, True)
                       if event.key==pygame.K_RIGHT:
                            self.board_state.change_faller_column(True, False)
                   else:
                        pass

    def redraw(self,w:int,h:int)->None:
         self.fill_board(self.surface)
         try:
              self.draw_font()
              self.draw_board_state()
         except board.GameOverError:
              self.game_over=True
              self.surface.blit(self.game_over_img,(self.window_w//2-w//2,self.window_h//2-h//2)) 
              pygame.mixer.music.pause()
              if not self.played_game_over:
                  self.game_over_sound.play()
                  self.played_game_over=True

         pygame.display.flip()

    def time_pass(self)->None:
        if self.animation_step>0:
            self.animation_step-=1
            if self.animation_step==0:
                self.board_state.clear_same_jewels()
            return
        
        self.board_state.matching_jewels()
        self.board_state.faller_down()

        if self.board_state.to_clear is not None:
             self.animation_step=3

        exists_true=any(any(col) for col in self.board_state.to_clear)
        if exists_true:
            self.clear_sound.play() 

    def restart(self):
         self.board_state=board.BoardState(6,13)
         self.block_state=board.BlockState(self.board_state)
         pygame.mixer.music.unpause()
         self.animation_step=0
         self.played_game_over=False
         self.game_over=False
         
            
    def _resize_surface(self,size:tuple[int,int])->None:
         pygame.display.set_mode(size,pygame.RESIZABLE)
         self.surface=pygame.display.get_surface()
         w,h=self.surface.get_size()
         self.window_w=w
         self.window_h=h
         self.board_view.resize(w,h)

         
    def fill_board(self,surface)->None:
         self.surface.blit(self.bg_img,(0,0))
         self.board_view.draw_board(surface)
         self.board_view.draw_grid(surface)

    def load_image(self)->tuple[int,int]:
         cell=self.board_view.cell_size
         self.block1=pygame.transform.scale(pygame.image.load("assets/block1.png"),(cell,cell))
         self.block2=pygame.transform.scale(pygame.image.load("assets/block2.png"),(cell,cell))
         self.block3=pygame.transform.scale(pygame.image.load("assets/block3.png"),(cell,cell))
         self.block4=pygame.transform.scale(pygame.image.load("assets/block4.png"),(cell,cell))
         self.block5=pygame.transform.scale(pygame.image.load("assets/block5.png"),(cell,cell))
         self.block6=pygame.transform.scale(pygame.image.load("assets/block6.png"),(cell,cell))
         self.bg_img=pygame.transform.scale(pygame.image.load("assets/bg_img.jpg"),(self.window_w,self.window_h))

         scale_factor = min(self.window_w / 4, self.window_h / 1)
         w = int(scale_factor * 4)
         h = int(scale_factor)
         self.game_over_img=pygame.transform.scale(pygame.image.load("assets/game_over.png"),(w,h))
         return w,h
    
    def draw_font(self)->None:
         text_surface=self.font.render(f"{self.board_state.score}",True,(218,41,28))
         self.surface.blit(text_surface,(self.window_w//13,self.window_h//10))

    def load_font(self)->None:
         self.font=pygame.font.Font("assets/cristal.ttf",48)
         
    def load_music(self)->None:
         self.clear_sound=pygame.mixer.Sound("assets/clear_sound.wav")
         self.game_over_sound=pygame.mixer.Sound("assets/game_over_sound.wav")
         pygame.mixer.music.load("assets/bg_music.mp3")
         pygame.mixer.music.set_volume(0.5)
         pygame.mixer.music.play(-1)
               
    def draw_board_state(self)->None:
        state=self.board_state.state
        faller=self.board_state.faller
        for i in range(self.board_state.row):
            for j in range(self.board_state.col):
                if state[j][i]=="+":
                    to_draw=None
                else:
                    to_draw=state[j][i]
                if faller is not None and not faller.has_frozen and j==faller.col:
                    bottom=faller.bottom_row
                    positions={bottom:faller.last,bottom-1:faller.middle,bottom-2:faller.first}
                    if i in positions:
                        to_draw=positions[i]
                if to_draw is not None:
                     to_clear=self.board_state.to_clear 
                     if to_clear is not None and to_clear[j][i]==True and self.animation_step%2==1:
                         continue
                     else:
                         self._draw_blocks(int(j),int(i),to_draw)
        if self.board_state.faller_out_of_bound:
            raise board.GameOverError

    def _draw_blocks(self,col:int,row:int,kind:str)->None:
         x,y=self.board_view.get_block_position(col,row)
         cell=self.board_view.cell_size
         block=kind.strip(" *")
         if block=="S":
              self.surface.blit(self.block1,(x,y))
         elif block=="T":
              self.surface.blit(self.block2,(x,y))
         elif block=="V":
              self.surface.blit(self.block3,(x,y))
         elif block=="W":
              self.surface.blit(self.block4,(x,y))
         elif block=="X":
              self.surface.blit(self.block5,(x,y))
         elif block=="Y":
              self.surface.blit(self.block6,(x,y))
         elif block=="Z":
              color_z=pygame.Color(246,223,153)
              pygame.draw.rect(self.surface,color_z,(x,y,cell,cell))



if __name__=="__main__":
     game=TetrisGame()
     game.run()
