import random
class GameOverError(Exception):
    pass
class BoardState():
    def __init__(self,col:int,row:int):
        self.col=col
        self.row=row
        self.state=[["+"]*self.row for _ in range(self.col)]
        self.active_faller=False
        self.faller=None
        self.to_clear=None
        self.faller_out_of_bound=False
        self.score=0
        

    def apply_gravity(self)->None:
        col= len(self.state)
        row=len(self.state[0])
        for j in range(col):
            block=[]
            for i in range(row):
                if self.state[j][i]!="+":
                    block.append(self.state[j][i])
            white_space=row-len(block)
            for k in range(white_space,row,1):
                self.state[j][k]=block[k-white_space]
            for m in range(white_space):
                self.state[j][m]="+"


    def matching_jewels(self)->list:
        to_clear=[[False for _ in range(self.row)] for _ in range(self.col)]
        directions=[(1,1),(1,0),(0,1),(1,-1)]
        for i in range(self.col):
            for j in range(self.row):
                if self.state[i][j]!="+":
                    for d1,d2 in directions:
                        coords=self._three_and_more_in_the_row(i,j,d1,d2)
                        if coords is not None:
                            for a,b in coords:
                                to_clear[a][b]=True
       
        for i in range(self.col):
            for j in range(self.row):
                if to_clear[i][j]:
                    new_state=self.state[i][j].strip()
                    self.state[i][j]=f"*{new_state}*"
        self.to_clear=to_clear

    def clear_same_jewels(self)->None:
        for i in range(self.col):
            for j in range(self.row):
                if self.to_clear[i][j]:
                    self.state[i][j]="+"
                    self.score+=10
        self.apply_gravity()
        self.to_clear=None

    def _is_valid_col_number(self,col:int)->bool:
        return 0<=col<self.col
    def _is_valid_row_number(self,row:int)->bool:
        return 0<=row<self.row   
    def _three_and_more_in_the_row(self,col:int,row:int,col_delta:int,row_delta:int)->list[tuple[int,int]]:
        start_position=self.state[col][row]
        coords=[]
        while self._is_valid_col_number(col)\
            and self._is_valid_row_number(row)\
            and self.state[col][row]==start_position:
            coords.append((col,row))
            col+=col_delta
            row+=row_delta       
        if len(coords)>=3:
            return coords
        else:
            return None

    def create_faller(self,col:int,first:str,middle:str,last:str):
        col_index=int(col)
        self.faller=Faller(col_index,first,middle,last)
        self.active_faller=True

    def faller_down(self)->None:
        if self.faller is None or not self.active_faller:
            return 
        col=self.faller.col
        bottom_row=self.faller.bottom_row
        next_bottom_row=bottom_row+1

        if next_bottom_row<self.row and self.state[col][next_bottom_row]=="+":
            self.faller.bottom_row=next_bottom_row
            if next_bottom_row==self.row-1 or self.state[col][next_bottom_row+1]!="+":
                self.faller.has_landed=True
            return
        
        if not self.faller.has_frozen:
            self.freeze_faller()

            
    def freeze_faller(self):
        bottom_row=self.faller.bottom_row
        faller=[self.faller.last,self.faller.middle,self.faller.first]
        col=self.faller.col
        for i,f in enumerate(faller):
            row=bottom_row-i
            if 0<=row<self.row:
                self.state[col][bottom_row-i]=f" {f} "
            else:
                self.faller_out_of_bound=True

        self.faller.has_frozen=True
        self.active_faller=False
        self.faller=None

    def change_faller_column(self,right:bool,left:bool)->bool:
        col=self.faller.col
        if right:
            moved_col=col+1
        elif left:
            moved_col=col-1
        if moved_col>=self.col:
            return
        bottom_row=self.faller.bottom_row
        for i in range(3):
            current_row=bottom_row-i
            if current_row>=0:
                if self.state[moved_col][current_row]=="+":
                    pass
                else:
                    return False
        self.faller.col=moved_col
        return True
                



class Faller(): 
    def __init__(self,col:int,first:str,middle:str,last:str):
        self.col=col
        self.first=first
        self.middle=middle
        self.last=last
        self.has_landed=False
        self.has_frozen=False
        self.bottom_row=0
        
    def rotate_faller(self)->None:
        temp=self.last
        self.last=self.middle
        self.middle=self.first
        self.first=temp 

class BlockState():
    def __init__(self,board_state:"BoardState")->None:
        self.board_state=board_state
    

    def create_random(self):
        block_list=["S","T","V","W","X","Y","Z"]
        faller=[]
        if not self.board_state.active_faller:
            for i in range(3):
                faller.append(block_list[random.randint(0,6)])
        full_col=[]
        for c in range(self.board_state.col):
            if self.board_state.state[c][0]!="+":
                full_col.append(c)
        f1,f2,f3=faller

        if len(full_col)==6:
            self.board_state.faller_out_of_bound=True
            return 
        else:
            while True:
                col=random.randint(0,5)
                if col not in full_col:
                    break
        self.board_state.create_faller(col,f1,f2,f3)



       

            


    



