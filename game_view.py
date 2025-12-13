import pygame


class BoardView():
    def __init__(self):
        self.col=6
        self.row=13
        self.board_color=pygame.Color(251,239,203)
        self.grid_color=pygame.Color(253,247,229)
    
    def resize(self,window_w,window_h):
        self.margin_frac=0.1
        usable_w=window_w*(1-2*self.margin_frac)
        usable_h=window_h*(1-2*self.margin_frac)
 
        self.cell_size=min(usable_w//6,usable_h//13)
        self.board_w=self.cell_size*6
        self.board_h=self.cell_size*13

        self.origin_x=(window_w-self.board_w)//2
        self.origin_y=(window_h-self.board_h)//2


    def draw_board(self,surface)->None:
        board_rect=pygame.Rect(self.origin_x,self.origin_y,self.col*self.cell_size,self.row*self.cell_size)
        pygame.draw.rect(surface,self.board_color,board_rect)

    def draw_grid(self,surface)->None:
        for r in range(self.row+1):
            y=self.origin_y+r*self.cell_size
            pygame.draw.line(surface,self.grid_color,(self.origin_x,y),(self.origin_x+self.board_w,y),1)
        for c in range(self.col+1):
            x=self.origin_x+c*self.cell_size
            pygame.draw.line(surface,self.grid_color,(x,self.origin_y),(x,self.origin_y+self.board_h),1)

    def get_block_position(self,col:int,row:int)->tuple[int,int]:
        x=self.origin_x+int(col)*self.cell_size
        y=self.origin_y+int(row)*self.cell_size
        return x,y
        
