import {getArtists} from "../services/artist_service.js";
import {getSongs} from "../services/song_service.js";


//Retrieve artist ID from URL

const params = new URLSearchParams(window.location.search);


const artistID = params.get("artist_id");


//Verify if artist ID exists

if(!artistID){
    throw new Error("Artist ID is missing from URL");

}
async function loadArtistDetails(){
    try {
        //Fetch artists and songs simultaneously

        const [artists, songs] = await Promise.all([
            getArtists(),
            getSongs()
        ]);

        //Find the selected artist
        const artist = artists.find(
            artist => artist.artist_id === artistID
        );

        //Verify artist exists
        if(!artist){
            throw new Error("Artist not found");
        }

        const artistImage = document.getElementById("artist-image");
        const artistName = document.getElementById("artist-name");
        const artistBio = document.getElementById("artist-bio");
        const artistAddress = document.getElementById("artist-address");

        artistImage.src=`../${artist.image_url}`;
        artistImage.alt=artist.name;

        artistName.textContent= `Name: ${artist.name}`;
        artistBio.textContent=`Biography:${artist.summary_bio}`;
        artistAddress.textContent=`Place of Origin: ${artist.address}`;



        //Find songs belongs to selected artist
        const artistSongs = songs.filter(
            song => song.artist_id === artistID
        );

        console.log(artist);
        console.log(artistSongs);

        const songList = document.getElementById("song-list");

        artistSongs.forEach(song=>{
            const songItem=document.createElement("li")
            songItem.textContent = 
                `${song.song_title}-${song.song_recognition}`;

                songList.appendChild(songItem);
        });

    }catch(error){
        console.error("Error loading artist details:",error);
    }
}

loadArtistDetails();