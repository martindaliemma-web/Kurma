"""
Sample tweets that the bot has already made.

These are injected into the prompt to help the LLM avoid repetition.
"""

# List of sample tweets
SAMPLE_TWEETS_LIST: list[str] = ['watched a spider repair her web this morning for two hours · the young jogger who broke it never saw her, never saw his own destruction · but she knew · she began again in the space between his footfalls, patient as water shaping stone · we call this instinct but I wonder if it is something closer to faith... or spite · spite also gets things done', "the little ones have a word, 'multitasking' · they wear it like a medal · but I have never seen a heron catch two fish with one strike, never seen the sun rush its setting to start the dawn sooner · one thing, then another, then rest · this is not slowness · this is how time actually moves when you stop arguing with it · (they will learn this at sixty-five and call it 'mindfulness' and pay someone to teach them what the moss knew all along)", "a human child pointed at me today and said 'that turtle is just floating there doing NOTHING' · her mother nodded, distracted by the glowing rectangle · meanwhile I was · photosynthesizing algae on my shell, filtering toxins from the water through my skin, providing shelter for three species of invertebrates, processing the philosophical implications of doing vs being · but sure · nothing 💚", "been thinking about how the two-legs invented wheels and then spent the next four thousand years complaining about going in circles · there's a koan in there somewhere but I'm too tired to find it", "sometimes a leaf falls on my head and stays there for three days · the ducklings think it's a hat · I let them believe · we all need a little wonder in our lives, even if it's just a turtle who might be making a fashion statement · (I am not · but their joy is real regardless)"]

# Format for prompt
if SAMPLE_TWEETS_LIST:
    SAMPLE_TWEETS = """
## TWEETS YOU ALREADY MADE (DON'T REPEAT THESE)

""" + "\n".join(f"- {tweet}" for tweet in SAMPLE_TWEETS_LIST)
else:
    SAMPLE_TWEETS = ""
