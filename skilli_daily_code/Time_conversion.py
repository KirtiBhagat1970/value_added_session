def convertSeconds(total_seconds: int) -> str:
    # Write your solution here
    hours=total_seconds//3600
    remaining=total_seconds%3600
    minute=remaining//60
    seconds=remaining%60
    return f"{hours:02d}:{minute:02d}:{seconds:02d}"

print(convertSeconds("01:01:01"))