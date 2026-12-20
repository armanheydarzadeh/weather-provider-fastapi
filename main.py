#imports and global variables
from fastapi import FastAPI , HTTPException
from pydantic import Field , BaseModel
from typing import Literal
import httpx


app = FastAPI()

#our structure
class WeatherResponse(BaseModel):
    provider : Literal["openweather" , "openmeteo"]
    temperature : float 
    humidity : float
    wind_speed : float 


#capabilities
@app.get("/Weather/openweather" , response_model= WeatherResponse)
async def get_openweather_weather(lat : float = Field(ge = -90 , le = 90) , lon : float = Field(ge = -180 , le = 180)):
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    api_key = "token"
    units = "metric"
    async with httpx.AsyncClient() as client :
        params = {"lat" : lat ,
                  "lon" : lon ,
                  "appid" : api_key,
                  "units" : units
        }
        try:
            response = await client.get(base_url , params=params)
            response.raise_for_status()
            data = response.json()
            temperature = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            wind_speed = data["wind"]["speed"]


        except httpx.HTTPError as e:
                                   raise HTTPException(
                                          status_code=502,
                                     detail=f"Weather provider error: {e}"
                                   )
        except KeyError :
                raise HTTPException(status_code=502 ,
                                     detail = "Invalid weather provider response")
    
      
    result = {
    "provider": "openweather",
    "temperature": temperature,
    "humidity": humidity,
    "wind_speed": wind_speed
}
    return result

        




@app.get("/Weather/openmeteo" , response_model= WeatherResponse)
async def get_openmeteo_weather(lat : float = Field(ge = -90 , le = 90) , lon : float = Field(ge = -180 , le = 180)): 
        base_url = "https://api.open-meteo.com/v1/forecast"
        async with httpx.AsyncClient() as client :
            params = {
    "latitude": lat,
    "longitude": lon,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    "temperature_unit": "celsius",
    "wind_speed_unit": "ms"
}
            try:
                 response = await client.get(base_url , params=params)
                 response.raise_for_status()
                 data = response.json()
                 temperature = data["current"]["temperature_2m"]
                 humidity = data["current"]["relative_humidity_2m"]
                 wind_speed = data["current"]["wind_speed_10m"]
            except httpx.HTTPError as e:
                                               raise HTTPException(
                                                      status_code=502,
                                                 detail=f"Weather provider error: {e}"
                                               )
            except KeyError :
                            raise HTTPException(status_code=502 ,
                                                 detail = "Invalid weather provider response")

        result = {"provider" : "openmeteo" ,
                  "temperature" : temperature ,
                  "humidity" : humidity ,
                  "wind_speed" : wind_speed
                  }
        return result




 










    



