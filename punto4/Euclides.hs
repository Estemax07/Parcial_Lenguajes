import System.Environment (getArgs)

mcdRec :: Integer -> Integer -> Integer
mcdRec a 0 = a
mcdRec a b = mcdRec b (a `mod` b)

main :: IO ()
main = do
    args <- getArgs
    case args of
        [a, b] -> print (mcdRec (read a) (read b))
        _      -> putStrLn "Uso: ./euclides_hs a b"
