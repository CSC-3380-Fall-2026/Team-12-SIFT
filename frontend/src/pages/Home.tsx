import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import './Home.css'

interface theBoards {

  id: string
  title: string
  lastAccessed: number

}

//dummy code until backend comes in
const initialBoards: theBoards[] = [

  {id: '1', title: 'Dummy 1', lastAccessed: 1700000400 },
  {id: '2', title: 'Dummy 2', lastAccessed: 1700000300 },
  {id: '3', title: 'Dummy 3', lastAccessed: 1700000200 },
  {id: '4', title: 'Dummy 4', lastAccessed: 1700000100 }
]


export function Home() {


//might need to be changed
const [board, setBoards] = useState<theBoards[]>(() => {
  const saved = localStorage.getItem('user_boards')
  return saved ? JSON.parse(saved): initialBoards
})
const navigate = useNavigate()

 const recentBoards = [...initialBoards]
    .sort((a, b) => b.lastAccessed - a.lastAccessed)
    .slice(0, 4)

  
  const openedBoard = (boardID: string) => {
    const updated = board.map((b) =>
        b.id === boardID ? {...b, lastAccessed: Date.now() } : b
    )
    setBoards(updated)
    localStorage.setItem('user_boards', JSON.stringify(updated))
    navigate('/workspace/{boardID}')
  }

  return (
    <div className="Signed-In-Home">

     <main className = "boards-area">
      <div className = "board-grid">
        {recentBoards.map((board) => 
          <button
              key = {board.id}
              type = "button"
              className = "board-card"
              onClick = {() => openedBoard(board.id)}
            >
              {board.title}
            </button>
        )}
      </div>
     </main>


    </div>
  )
}
