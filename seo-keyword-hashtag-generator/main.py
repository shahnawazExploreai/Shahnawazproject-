
# SEO Keyword + Hashtag Generator for YouTube creators
def keywords(topic):
    t = topic.lower()
    base = [t, f'{t} hindi', f'{t} explained', f'{t} kya hai', f'{t} facts',
            f'{t} mystery', f'{t} in hindi', f'{t} full video', f'{t} episode 1',
            f'what is {t}', f'{t} documentary hindi']
    return base

def hashtags(topic):
    words = topic.lower().replace('-', ' ').split()
    tags = ['#' + ''.join(words), '#' + words[0], '#hindi', '#viral',
            '#trending', '#india', '#facts', '#mystery', '#youtubeindia']
    return list(dict.fromkeys(tags))

def demo():
    topic = 'Black Hole'
    lines = [f'SEO Keyword Hashtag Generator - topic: {topic}',
             'Keywords/tags: ' + ', '.join(keywords(topic)),
             'Hashtags: ' + ' '.join(hashtags(topic))]
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
