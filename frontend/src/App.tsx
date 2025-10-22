import { useState, useEffect } from 'react'
import { MessageCircle, Heart, X, RotateCcw, Bookmark } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import './App.css'

interface ContentCard {
  id: string
  title: string
  description: string
  category: string
  imageUrl: string
  url?: string
  tags: string[]
}

function App() {
  const [cards, setCards] = useState<ContentCard[]>([])
  const [currentCardIndex, setCurrentCardIndex] = useState(0)
  const [chatMessage, setChatMessage] = useState('')
  const [chatResponse, setChatResponse] = useState('')
  const [likedCards, setLikedCards] = useState<ContentCard[]>([])
  const [showLiked, setShowLiked] = useState(false)
  const [isLoading, setIsLoading] = useState(false)

  const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

  const fetchCards = async () => {
    try {
      const response = await fetch(`${API_URL}/api/cards`)
      const data = await response.json()
      setCards(data)
      setCurrentCardIndex(0)
    } catch (error) {
      console.error('Error fetching cards:', error)
    }
  }

  const handleChat = async () => {
    if (!chatMessage.trim()) return
    
    setIsLoading(true)
    try {
      const response = await fetch(`${API_URL}/api/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: chatMessage }),
      })
      const data = await response.json()
      setChatResponse(data.response)
      setCards(data.cards)
      setCurrentCardIndex(0)
      setChatMessage('')
    } catch (error) {
      console.error('Error sending chat message:', error)
    } finally {
      setIsLoading(false)
    }
  }

  const handleSwipe = async (action: 'like' | 'dislike') => {
    const currentCard = cards[currentCardIndex]
    if (!currentCard) return

    try {
      await fetch(`${API_URL}/api/swipe`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ cardId: currentCard.id, action }),
      })
      
      if (action === 'like') {
        setLikedCards(prev => [...prev, currentCard])
      }
      
      setCurrentCardIndex(prev => prev + 1)
    } catch (error) {
      console.error('Error swiping card:', error)
    }
  }

  const fetchLikedCards = async () => {
    try {
      const response = await fetch(`${API_URL}/api/liked`)
      const data = await response.json()
      setLikedCards(data)
    } catch (error) {
      console.error('Error fetching liked cards:', error)
    }
  }

  useEffect(() => {
    fetchCards()
  }, [])

  const currentCard = cards[currentCardIndex]

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-50 to-pink-50 p-4">
      <div className="max-w-md mx-auto">
        <header className="text-center mb-6">
          <h1 className="text-3xl font-bold text-gray-800 mb-2">ContentSwipe</h1>
          <p className="text-gray-600">Discover content tailored to your interests</p>
        </header>

        <div className="mb-6 space-y-4">
          <div className="flex gap-2">
            <Input
              placeholder="Tell me what you're interested in..."
              value={chatMessage}
              onChange={(e) => setChatMessage(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && handleChat()}
              className="flex-1"
            />
            <Button onClick={handleChat} disabled={isLoading} className="px-6">
              <MessageCircle className="w-4 h-4" />
            </Button>
          </div>
          
          {chatResponse && (
            <div className="bg-blue-50 border border-blue-200 rounded-lg p-3">
              <p className="text-blue-800 text-sm">{chatResponse}</p>
            </div>
          )}
        </div>

        <div className="flex justify-center gap-4 mb-6">
          <Button
            variant={!showLiked ? "default" : "outline"}
            onClick={() => setShowLiked(false)}
            className="flex items-center gap-2"
          >
            <RotateCcw className="w-4 h-4" />
            Discover
          </Button>
          <Button
            variant={showLiked ? "default" : "outline"}
            onClick={() => {
              setShowLiked(true)
              fetchLikedCards()
            }}
            className="flex items-center gap-2"
          >
            <Bookmark className="w-4 h-4" />
            Saved ({likedCards.length})
          </Button>
        </div>

        {showLiked ? (
          <div className="space-y-4">
            {likedCards.length === 0 ? (
              <div className="text-center py-8">
                <p className="text-gray-500">No saved content yet. Start swiping to save content!</p>
              </div>
            ) : (
              likedCards.map((card) => (
                <Card key={card.id} className="overflow-hidden">
                  <div className="h-48 bg-cover bg-center" style={{ backgroundImage: `url(${card.imageUrl})` }} />
                  <CardHeader>
                    <div className="flex justify-between items-start">
                      <Badge variant="secondary">{card.category}</Badge>
                    </div>
                    <CardTitle className="text-lg">{card.title}</CardTitle>
                    <CardDescription>{card.description}</CardDescription>
                  </CardHeader>
                  <CardContent>
                    <div className="flex flex-wrap gap-1">
                      {card.tags.map((tag) => (
                        <Badge key={tag} variant="outline" className="text-xs">
                          {tag}
                        </Badge>
                      ))}
                    </div>
                    {card.url && (
                      <Button asChild className="w-full mt-3">
                        <a href={card.url} target="_blank" rel="noopener noreferrer">
                          Read More
                        </a>
                      </Button>
                    )}
                  </CardContent>
                </Card>
              ))
            )}
          </div>
        ) : (
          <div className="relative">
            {currentCard ? (
              <Card className="overflow-hidden shadow-lg">
                <div className="h-64 bg-cover bg-center" style={{ backgroundImage: `url(${currentCard.imageUrl})` }} />
                <CardHeader>
                  <div className="flex justify-between items-start">
                    <Badge variant="secondary">{currentCard.category}</Badge>
                  </div>
                  <CardTitle className="text-xl">{currentCard.title}</CardTitle>
                  <CardDescription className="text-base">{currentCard.description}</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="flex flex-wrap gap-1 mb-4">
                    {currentCard.tags.map((tag) => (
                      <Badge key={tag} variant="outline" className="text-xs">
                        {tag}
                      </Badge>
                    ))}
                  </div>
                  
                  <div className="flex justify-center gap-4">
                    <Button
                      variant="outline"
                      size="lg"
                      onClick={() => handleSwipe('dislike')}
                      className="flex items-center gap-2 border-red-200 text-red-600 hover:bg-red-50"
                    >
                      <X className="w-5 h-5" />
                      Pass
                    </Button>
                    <Button
                      size="lg"
                      onClick={() => handleSwipe('like')}
                      className="flex items-center gap-2 bg-green-600 hover:bg-green-700"
                    >
                      <Heart className="w-5 h-5" />
                      Save
                    </Button>
                  </div>
                  
                  {currentCard.url && (
                    <Button asChild variant="outline" className="w-full mt-3">
                      <a href={currentCard.url} target="_blank" rel="noopener noreferrer">
                        Read More
                      </a>
                    </Button>
                  )}
                </CardContent>
              </Card>
            ) : (
              <div className="text-center py-12">
                <p className="text-gray-500 mb-4">No more cards to show!</p>
                <Button onClick={fetchCards} className="flex items-center gap-2 mx-auto">
                  <RotateCcw className="w-4 h-4" />
                  Load More Content
                </Button>
              </div>
            )}
            
            {cards.length > 0 && currentCardIndex < cards.length && (
              <div className="text-center mt-4">
                <p className="text-sm text-gray-500">
                  {currentCardIndex + 1} of {cards.length}
                </p>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  )
}

export default App
