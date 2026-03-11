class SpellChecker:
    def __init__(self):
        self.dictionary = set()
        self.word_frequency = {}
        self.load_dictionary()
    
    def load_dictionary(self):
        """Load built-in dictionary with common words"""
        common_words = [
            'the', 'be', 'to', 'of', 'and', 'a', 'in', 'that', 'have', 'i',
            'it', 'for', 'not', 'on', 'with', 'he', 'as', 'you', 'do', 'at',
            'this', 'but', 'his', 'by', 'from', 'they', 'we', 'say', 'her', 'she',
            'or', 'an', 'will', 'my', 'one', 'all', 'would', 'there', 'their', 'what',
            'so', 'up', 'out', 'if', 'about', 'who', 'get', 'which', 'go', 'me',
            'when', 'make', 'can', 'like', 'time', 'no', 'just', 'him', 'know', 'take',
            'people', 'into', 'year', 'your', 'good', 'some', 'could', 'them', 'see', 'other',
            'than', 'then', 'now', 'look', 'only', 'come', 'its', 'over', 'think', 'also',
            'back', 'after', 'use', 'two', 'how', 'our', 'work', 'first', 'well', 'way',
            'even', 'new', 'want', 'because', 'any', 'these', 'give', 'day', 'most', 'us',
            'hello', 'world', 'computer', 'program', 'python', 'code', 'data', 'file', 'system',
            'user', 'name', 'number', 'string', 'list', 'function', 'class', 'object', 'method',
            'variable', 'value', 'type', 'error', 'message', 'text', 'word', 'line', 'read',
            'write', 'open', 'close', 'create', 'delete', 'update', 'search', 'find', 'replace',
            'add', 'remove', 'insert', 'sort', 'filter', 'map', 'reduce', 'loop', 'condition',
            'check', 'test', 'debug', 'run', 'execute', 'compile', 'build', 'deploy', 'install',
            'quick', 'brown', 'fox', 'jumps', 'lazy', 'dog', 'cat', 'bird', 'fish', 'tree',
            'house', 'car', 'book', 'table', 'chair', 'door', 'window', 'phone', 'email', 'web',
            'internet', 'network', 'server', 'client', 'database', 'query', 'result', 'output',
            'input', 'process', 'thread', 'memory', 'disk', 'cpu', 'ram', 'storage', 'backup',
            'restore', 'save', 'load', 'import', 'export', 'format', 'parse', 'validate', 'convert',
            'calculate', 'compute', 'analyze', 'generate', 'display', 'show', 'hide', 'enable',
            'disable', 'start', 'stop', 'pause', 'resume', 'continue', 'break', 'return', 'exit',
            'help', 'info', 'about', 'version', 'license', 'copyright', 'author', 'date', 'time',
            'today', 'tomorrow', 'yesterday', 'week', 'month', 'year', 'hour', 'minute', 'second',
            'morning', 'afternoon', 'evening', 'night', 'day', 'monday', 'tuesday', 'wednesday',
            'thursday', 'friday', 'saturday', 'sunday', 'january', 'february', 'march', 'april',
            'may', 'june', 'july', 'august', 'september', 'october', 'november', 'december',
            'red', 'blue', 'green', 'yellow', 'black', 'white', 'orange', 'purple', 'pink', 'brown',
            'big', 'small', 'large', 'tiny', 'huge', 'little', 'great', 'nice', 'bad', 'good',
            'happy', 'sad', 'angry', 'excited', 'tired', 'hungry', 'thirsty', 'hot', 'cold', 'warm',
            'fast', 'slow', 'quick', 'rapid', 'swift', 'easy', 'hard', 'difficult', 'simple', 'complex',
            'right', 'wrong', 'correct', 'incorrect', 'true', 'false', 'yes', 'no', 'maybe', 'sure',
            'please', 'thank', 'thanks', 'sorry', 'excuse', 'welcome', 'goodbye', 'bye', 'hi', 'hey',
            'man', 'woman', 'child', 'boy', 'girl', 'baby', 'person', 'friend', 'family', 'parent',
            'mother', 'father', 'sister', 'brother', 'son', 'daughter', 'husband', 'wife', 'teacher',
            'student', 'doctor', 'nurse', 'engineer', 'manager', 'worker', 'employee', 'boss', 'team',
            'group', 'company', 'business', 'office', 'school', 'university', 'college', 'hospital',
            'store', 'shop', 'market', 'restaurant', 'hotel', 'bank', 'library', 'museum', 'park',
            'city', 'town', 'village', 'country', 'state', 'nation', 'world', 'earth', 'planet',
            'space', 'sky', 'sun', 'moon', 'star', 'cloud', 'rain', 'snow', 'wind', 'storm',
            'water', 'fire', 'air', 'land', 'sea', 'ocean', 'river', 'lake', 'mountain', 'hill',
            'food', 'drink', 'eat', 'cook', 'meal', 'breakfast', 'lunch', 'dinner', 'snack', 'dessert',
            'fruit', 'vegetable', 'meat', 'bread', 'rice', 'pasta', 'pizza', 'burger', 'sandwich',
            'coffee', 'tea', 'milk', 'juice', 'soda', 'beer', 'wine', 'sugar', 'salt', 'pepper',
            'love', 'hate', 'like', 'dislike', 'enjoy', 'prefer', 'want', 'need', 'wish', 'hope',
            'believe', 'think', 'feel', 'know', 'understand', 'learn', 'teach', 'study', 'practice',
            'play', 'game', 'sport', 'music', 'song', 'dance', 'art', 'paint', 'draw', 'write',
            'read', 'watch', 'listen', 'speak', 'talk', 'tell', 'ask', 'answer', 'question', 'reply',
            'send', 'receive', 'give', 'take', 'buy', 'sell', 'pay', 'cost', 'price', 'money',
            'dollar', 'euro', 'pound', 'cent', 'cash', 'card', 'credit', 'debit', 'account', 'balance',
            'walk', 'run', 'jump', 'climb', 'swim', 'fly', 'drive', 'ride', 'travel', 'visit',
            'arrive', 'leave', 'stay', 'wait', 'move', 'turn', 'push', 'pull', 'lift', 'carry',
            'hold', 'catch', 'throw', 'kick', 'hit', 'touch', 'feel', 'smell', 'taste', 'hear',
            'see', 'look', 'watch', 'view', 'observe', 'notice', 'find', 'discover', 'explore',
            'build', 'make', 'create', 'design', 'develop', 'improve', 'fix', 'repair', 'clean',
            'wash', 'dry', 'iron', 'fold', 'pack', 'unpack', 'organize', 'arrange', 'prepare',
            'ready', 'done', 'finish', 'complete', 'end', 'begin', 'start', 'continue', 'stop',
            'change', 'switch', 'replace', 'exchange', 'trade', 'share', 'divide', 'split', 'join',
            'connect', 'disconnect', 'link', 'attach', 'detach', 'bind', 'unbind', 'lock', 'unlock',
            'remember', 'forget', 'recall', 'remind', 'memorize', 'recognize', 'identify', 'distinguish',
            'compare', 'contrast', 'match', 'differ', 'similar', 'same', 'different', 'equal', 'unequal',
            'more', 'less', 'much', 'many', 'few', 'several', 'enough', 'too', 'very', 'quite',
            'really', 'actually', 'probably', 'possibly', 'certainly', 'definitely', 'absolutely',
            'always', 'never', 'sometimes', 'often', 'rarely', 'seldom', 'usually', 'normally',
            'already', 'yet', 'still', 'again', 'once', 'twice', 'thrice', 'forever', 'ever',
            'here', 'there', 'where', 'everywhere', 'nowhere', 'somewhere', 'anywhere', 'near', 'far',
            'inside', 'outside', 'above', 'below', 'under', 'over', 'between', 'among', 'beside',
            'behind', 'front', 'left', 'right', 'top', 'bottom', 'middle', 'center', 'edge', 'corner',
            # Common names
            'alice', 'bob', 'charlie', 'david', 'emma', 'frank', 'grace', 'henry', 'ivy', 'jack',
            'kate', 'liam', 'mary', 'noah', 'olivia', 'peter', 'quinn', 'rose', 'sam', 'tom',
            'uma', 'victor', 'wendy', 'xavier', 'yara', 'zoe', 'adam', 'bella', 'chris', 'diana',
            'ethan', 'fiona', 'george', 'hannah', 'isaac', 'julia', 'kevin', 'laura', 'mike', 'nancy',
            'oscar', 'paula', 'rachel', 'steve', 'tina', 'ursula', 'vicky', 'william', 'yvonne', 'zack',
            'alex', 'anna', 'ben', 'clara', 'daniel', 'emily', 'fred', 'gina', 'harry', 'irene',
            'james', 'karen', 'luke', 'maria', 'nick', 'olive', 'paul', 'rita', 'sean', 'tracy',
            'sandhya', 'sandesh', 'mahesh', 'junnuu', 'dinesh', 'yash', 'yashnaa', 'yashika',
            'john', 'sarah', 'michael', 'jessica', 'robert', 'jennifer', 'lisa', 'mark', 'linda',
            # Telugu names
            'venkat', 'lakshmi', 'krishna', 'sai', 'prasad', 'ramesh', 'suresh', 'rajesh', 'vijay',
            'ravi', 'kumar', 'rao', 'reddy', 'naidu', 'chowdary', 'murthy', 'sharma', 'varma',
            'srinivas', 'venkateswara', 'anand', 'anil', 'ashok', 'bala', 'chandra', 'devi', 'gopi',
            'hari', 'indira', 'jaya', 'kiran', 'madhavi', 'naga', 'padma', 'radha', 'sita', 'uma',
            'vani', 'yamuna', 'arjun', 'bhanu', 'chaitanya', 'deepak', 'eswari', 'ganesh', 'harsha',
            'jagadish', 'karthik', 'latha', 'manoj', 'naveen', 'pavan', 'raghu', 'santosh', 'tarun',
            'usha', 'vasudha', 'yashwanth', 'anusha', 'bhavani', 'chandrika', 'divya', 'gayatri',
            'hemanth', 'jyothi', 'kavitha', 'lalitha', 'manjula', 'nirmala', 'priya', 'ramya',
            'savitri', 'swathi', 'tejaswi', 'vaishnavi', 'bharat', 'charan', 'dharma', 'gopal',
            'hanuman', 'indra', 'janaki', 'kamala', 'leela', 'mohan', 'narayana', 'parvati',
            'rama', 'saraswati', 'tulasi', 'vishnu', 'anjali', 'bindu', 'chitra', 'durga',
            'gowri', 'hema', 'jhansi', 'keerthi', 'lavanya', 'meena', 'neelima', 'pooja',
            'rekha', 'shailaja', 'tanuja', 'vineeta', 'aparna', 'bhargavi', 'deepthi', 'geetha',
            'hymavathi', 'jayanthi', 'kalyani', 'madhuri', 'nandini', 'pavani', 'rohini', 'sowmya',
            'triveni', 'varalakshmi', 'abhishek', 'balaji', 'chiranjeevi', 'dheeraj', 'eswar',
            'girish', 'harish', 'jagath', 'kalyan', 'lokesh', 'mahendra', 'nithin', 'prakash',
            'ranjith', 'sagar', 'teja', 'uday', 'vamsi', 'yaswanth', 'aditya', 'bharath', 'chetan',
            'dinesh', 'gautam', 'hemanth', 'jayanth', 'karthikeya', 'manikanta', 'nikhil', 'pranav',
            'raghav', 'siddharth', 'tanmay', 'varun', 'akash', 'bhavesh', 'darshan', 'ganesh',
            'hrithik', 'ishaan', 'keshav', 'manish', 'naren', 'omkar', 'prajwal', 'rohan',
            'shiva', 'tushar', 'vivek', 'yuvraj', 'amrutha', 'bhavya', 'charitha', 'deeksha',
            'eshwari', 'harini', 'ishitha', 'jyotsna', 'keerthana', 'likhitha', 'mounika',
            'nikitha', 'pallavi', 'rachana', 'sahithi', 'thanuja', 'varsha', 'akshara', 'bhoomika',
            'chaitra', 'dhanush', 'greeshma', 'harshitha', 'jahnavi', 'komal', 'manasa', 'navya',
            'pranathi', 'rithika', 'sravya', 'tejaswini', 'vennela',
            'richard', 'patricia', 'joseph', 'susan', 'thomas', 'elizabeth', 'charles', 'barbara',
            'andrew', 'margaret', 'ryan', 'amy', 'jason', 'melissa', 'brian', 'michelle', 'eric',
            'kimberly', 'jeffrey', 'angela', 'gary', 'helen', 'timothy', 'deborah', 'jose', 'stephanie',
            'larry', 'rebecca', 'frank', 'sharon', 'scott', 'cynthia', 'eric', 'kathleen', 'stephen',
            'amy', 'raymond', 'shirley', 'gregory', 'anna', 'joshua', 'brenda', 'jerry', 'pamela',
            'dennis', 'nicole', 'walter', 'samantha', 'patrick', 'katherine', 'peter', 'christine',
            'harold', 'debra', 'douglas', 'rachel', 'henry', 'catherine', 'carl', 'carolyn', 'arthur',
            'janet', 'ryan', 'ruth', 'roger', 'maria', 'joe', 'heather', 'juan', 'diane', 'jack',
            'virginia', 'albert', 'julie', 'jonathan', 'joyce', 'justin', 'victoria', 'terry', 'kelly',
            'gerald', 'christina', 'keith', 'lauren', 'samuel', 'joan', 'willie', 'evelyn', 'ralph',
            'judith', 'lawrence', 'megan', 'nicholas', 'cheryl', 'roy', 'andrea', 'benjamin', 'hannah',
            'bruce', 'jacqueline', 'brandon', 'martha', 'adam', 'gloria', 'harry', 'teresa', 'fred',
            'kathryn', 'wayne', 'sara', 'billy', 'janice', 'steve', 'jean', 'louis', 'alice', 'jeremy',
            'doris', 'aaron', 'madison', 'randy', 'abigail', 'howard', 'julia', 'eugene', 'judy',
            'carlos', 'grace', 'russell', 'amber', 'bobby', 'denise', 'victor', 'danielle', 'martin',
            'brittany', 'ernest', 'rose', 'phillip', 'diana', 'todd', 'natalie', 'jesse', 'sophia',
            'craig', 'alexis', 'alan', 'lori', 'shawn', 'kayla', 'clarence', 'jane'
        ]
        
        for i, word in enumerate(common_words):
            self.dictionary.add(word.lower())
            self.word_frequency[word.lower()] = len(common_words) - i
    
    def levenshtein_distance(self, s1, s2):
        """Calculate Levenshtein distance between two strings"""
        if len(s1) < len(s2):
            return self.levenshtein_distance(s2, s1)
        
        if len(s2) == 0:
            return len(s1)
        
        previous_row = range(len(s2) + 1)
        for i, c1 in enumerate(s1):
            current_row = [i + 1]
            for j, c2 in enumerate(s2):
                insertions = previous_row[j + 1] + 1
                deletions = current_row[j] + 1
                substitutions = previous_row[j] + (c1 != c2)
                current_row.append(min(insertions, deletions, substitutions))
            previous_row = current_row
        
        return previous_row[-1]
    
    def is_correct(self, word):
        """Check if word is in dictionary"""
        return word.lower() in self.dictionary
    
    def suggest_corrections(self, word, max_suggestions=5, max_distance=2):
        """Suggest corrections for misspelled word"""
        word = word.lower()
        suggestions = []
        
        for dict_word in self.dictionary:
            distance = self.levenshtein_distance(word, dict_word)
            if distance <= max_distance:
                frequency = self.word_frequency.get(dict_word, 1)
                score = 100 - (distance * 20) + (frequency / 100)
                suggestions.append((dict_word, distance, score))
        
        suggestions.sort(key=lambda x: (-x[2], x[1], x[0]))
        return suggestions[:max_suggestions]
    
    def check_sentence(self, sentence):
        """Check all words in a sentence"""
        import re
import utils.transport
import utils.session
        words = re.findall(r"\b[\w']+\b", sentence)
        results = []
        
        for word in words:
            clean_word = re.sub(r'[^a-zA-Z]', '', word).lower()
            if clean_word:
                is_correct = self.is_correct(clean_word)
                suggestions = [] if is_correct else self.suggest_corrections(clean_word, 3)
                results.append({
                    'word': word,
                    'correct': is_correct,
                    'suggestions': suggestions
                })
        
        return results
    
    def add_word(self, word):
        """Add word to dictionary"""
        word = word.lower()
        if word in self.dictionary:
            return False
        self.dictionary.add(word)
        self.word_frequency[word] = 50
        return True
    
    def get_stats(self):
        """Get dictionary statistics"""
        return {
            'total_words': len(self.dictionary),
            'avg_word_length': sum(len(w) for w in self.dictionary) / len(self.dictionary)
        }

def main():
    print("=== Spell Checker ===\n")
    
    checker = SpellChecker()
    
    print("Commands:")
    print("  check <word>       - Check if word is spelled correctly")
    print("  suggest <word>     - Get spelling suggestions")
    print("  sentence <text>    - Check entire sentence")
    print("  add <word>         - Add word to dictionary")
    print("  stats              - Show dictionary statistics")
    print("  help               - Show examples")
    print("  exit               - Quit\n")
    
    while True:
        try:
            cmd = input("spell> ").strip().split(maxsplit=1)
            
            if not cmd:
                continue
            
            if cmd[0] == 'exit':
                break
            
            elif cmd[0] == 'check' and len(cmd) > 1:
                word = cmd[1]
                if checker.is_correct(word):
                    print(f"✓ '{word}' is spelled correctly\n")
                else:
                    print(f"✗ '{word}' is misspelled")
                    suggestions = checker.suggest_corrections(word, 3)
                    if suggestions:
                        print(f"\nDid you mean:")
                        for i, (sugg, dist, score) in enumerate(suggestions, 1):
                            print(f"  {i}. {sugg}")
                    print()
            
            elif cmd[0] == 'suggest' and len(cmd) > 1:
                word = cmd[1]
                suggestions = checker.suggest_corrections(word)
                if suggestions:
                    print(f"Suggestions for '{word}':")
                    for i, (sugg, dist, score) in enumerate(suggestions, 1):
                        print(f"{i}. {sugg} (distance: {dist}, score: {score:.1f})")
                else:
                    print(f"No suggestions found for '{word}'")
                print()
            
            elif cmd[0] == 'sentence' and len(cmd) > 1:
                sentence = cmd[1]
                print("Checking sentence...\n")
                results = checker.check_sentence(sentence)
                
                for result in results:
                    if result['correct']:
                        print(f"✓ '{result['word']}' is correct")
                    else:
                        print(f"✗ '{result['word']}' is misspelled")
                        if result['suggestions']:
                            sugg_words = [s[0] for s in result['suggestions']]
                            print(f"  Suggestions: {', '.join(sugg_words)}")
                print()
            
            elif cmd[0] == 'add' and len(cmd) > 1:
                word = cmd[1]
                if checker.add_word(word):
                    print(f"Added '{word}' to dictionary\n")
                else:
                    print(f"'{word}' already in dictionary\n")
            
            elif cmd[0] == 'stats':
                stats = checker.get_stats()
                print(f"Dictionary Statistics:\n")
                print(f"Total Words: {stats['total_words']}")
                print(f"Avg Word Length: {stats['avg_word_length']:.1f} characters\n")
            
            elif cmd[0] == 'help':
                print("Examples:")
                print("  check hello")
                print("  check wrld")
                print("  suggest wrld")
                print("  sentence The quik brown fox")
                print("  add myword")
                print("  stats\n")
            
            else:
                print("Invalid command or missing arguments\n")
                
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break

if __name__ == '__main__':
    main()
