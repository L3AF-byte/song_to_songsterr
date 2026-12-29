import serpapi
import asyncio
import webbrowser
from winrt.windows.media.control import \
GlobalSystemMediaTransportControlsSessionManager as MediaManager


# Finder den nuværende sang der spilles på devicen
async def get_current_track():

    media_manager = await MediaManager.request_async()
    
    current_session = media_manager.get_current_session()
    
    if current_session:
        media_properties = await current_session.try_get_media_properties_async()
        
        track_title = media_properties.title
        track_artist = media_properties.artist
        
        return {
            "title": track_title,
            "artist": track_artist
        }
    else:
        return None

async def serpapi_search(current_track):
    client = serpapi.Client(api_key="ef023a47461f7b8a75206ed5f06f4faf454b267ad56a856c3a55b638b80239d0")

    # Udfører en søgning på Google for at se om der er et link
    results = client.search({
        "engine": "google",
        "q": "site:www.songsterr.com " + current_track["title"],
    })

    # Henter de resultater fra søgningen
    organic_results = results["organic_results"]
    
    # Tjekker om der er et link til Songsterr i de organiske resultater
    site = "https://www.songsterr.com"
    title = current_track["title"].replace(" ", "-").replace("+", "").replace("=", "").replace("--", "-").replace("(", "").replace(")", "").lower()
    for result in organic_results:

        # Hvis der er et link til Songsterr og at titlen matcher, åbner det linket og returnerer det. Ellers returner None
        if site in result["link"]:
            print(f"Found Songsterr link: {result['link']}")
            webbrowser.open(result["link"])
            return result["link"]
        
        else:
            print("No Songsterr link found in the search results.")           
            print(result["link"])
            print(title)
            return None

async def main():
    # Henter den nuværende sang der spilles på devicen
    current_track = await get_current_track()
    # Tjekker om der er en sang der spilles, hvis der er, printer den sangen og udfører en søgning på Google for at finde et link til Songsterr.
    # Hvis der ikke er en sang der spilles, printer den en besked om det.
    if current_track:
        print(f"Current Track: {current_track['title']} by {current_track['artist']}")
        await serpapi_search(current_track)


    else:
        print("No track is currently playing.")

#køre hele programmet.
#asyncio betyder at programmet kører asynkront, hvilket betyder at det kan udføre flere opgaver samtidigt uden at blokere hinanden.
asyncio.run(main())