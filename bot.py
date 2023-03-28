import discord, lookup, requests, EPSILON

bot = discord.Bot()


async def getLineTypes(ctx: discord.AutocompleteContext):
  sport = ctx.options['sport']
  if sport == 'NBA':
    return ['3p', 'ft', 'trb', 'ast', 'stl', 'blk', 'tov', 'pts']
  else:
    return ['COMING SOON']

@bot.slash_command(name="prob",description="Calculates the probability of the line hitting under or over the target")
async def prob_command(
  ctx: discord.ApplicationContext,
  sport: discord.Option(str, choices=['NBA', 'MLB', 'MLS', 'NFL', 'PGA'], description="Choose the sport for the analysis"),
  player: discord.Option(str, description="Get a player's Player ID by using the \"/lookup\" command"),
  line: discord.Option(str, autocomplete=discord.utils.basic_autocomplete(getLineTypes), description="Choose the betting line"),
  target: discord.Option(float, min_value=0.5, description="Enter the projected target")
):
 over,under = lookup.doLookup(player,line,target)
 await ctx.respond(f'Probability of {player} hitting over/under {target} {line} is:\n\tOver: {str(round(over,2))}%\n\tUnder: {str(round(under,2))}%')

@bot.slash_command(name="lookup",description="Lookup a player ID from a name")
async def lookup_command(
  ctx: discord.ApplicationContext,
  sport: discord.Option(str, choices=['NBA', 'MLB', 'MLS', 'NFL', 'PGA'], description="Choose the sport for the lookup"),
  player: discord.Option(str, description="Enter the player's name")
):
  lookupReturn = lookup.getPlayerID(player)
  await ctx.respond(f'Lookup of player {player} for sport {sport} is: {lookupReturn}')

@bot.slash_command(name="profile",description="Shows an in-depth view of a player's profile")
async def profile_command(
  ctx: discord.ApplicationContext,
  sport: discord.Option(str,choices=['NBA', 'MLB', 'MLS', 'NFL', 'PGA'],description="Choose the sport for the lookup"),
  playerid: discord.Option(str, description="Get a player's Player ID by using the \"/lookup\" command")
):
  profileReturn = EPSILON.getProfile(playerid)
  await ctx.respond(embed=profileReturn)


bot.run("MTA4ODk1NDEzOTQ5ODc3ODYzNA.GeW3qi.H_RVkvOjoZdzRsCu1VbDKRrWVMqvV3OzCcrN-w")