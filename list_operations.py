#!/usr/bin/env python3

from itertools import compress

def filt_list(l, f, *args):
        '''
        Takes a list to filter, a function that will return a bool list representing
        the filter action to be taken, and any arguments for the filtering function
        '''
        # If other arguments are provided, use them
        a = [*args]
        if (len(a) > 0):
                b = [ f(x, a[0]) for x in l ]
        else:
                b = [ f(x) for x in l ]
        return list( compress(l, b) )


def flatten_list(l):
        return [item for sublist in l for item in sublist]

def newline_join_list(l):
	return '\n'.join(l)
