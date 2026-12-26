"""WCAG contrast for two opaque sRGB hex colors. No dependencies."""
import argparse
import re

def luminance(value):
    if not re.fullmatch(r'#[a-fA-F0-9]{6}', value):
        raise ValueError('Use #RRGGBB opaque sRGB colors')
    channels = [int(value[i:i+2],16)/255 for i in (1,3,5)]
    return sum(w * (v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4)
               for w,v in zip((0.2126,0.7152,0.0722),channels))

def ratio(one,two):
    a,b=sorted([luminance(one),luminance(two)])
    return (b+0.05)/(a+0.05)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('foreground')
    parser.add_argument('background')
    parser.add_argument('--role',choices=['normal','large','nontext'],default='normal')
    args=parser.parse_args()
    try:
        score=ratio(args.foreground,args.background)
    except ValueError as err:
        parser.error(str(err))
    threshold=4.5 if args.role=='normal' else 3
    print(f'{score:.5f}:1',args.role,'PASS' if score>=threshold else 'FAIL')
    raise SystemExit(0 if score>=threshold else 1)
