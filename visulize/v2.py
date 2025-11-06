import folium
from geopy.distance import great_circle

# Data containing paths with edges (new format)
data ={
  "paths": [
    {
      "algorithm": "OSMnx k-shortest paths",
      "edges": [
        {
          "end_node": {
            "latitude": 17.4353799,
            "longitude": 78.4449259
          },
          "length_meters": 48.09,
          "rating": 0.2740627055,
          "start_node": {
            "latitude": 17.4357507,
            "longitude": 78.4446926
          }
        },
        {
          "end_node": {
            "latitude": 17.4352548,
            "longitude": 78.4450035
          },
          "length_meters": 16.16,
          "rating": 0.2509410289,
          "start_node": {
            "latitude": 17.4353799,
            "longitude": 78.4449259
          }
        },
        {
          "end_node": {
            "latitude": 17.4351153,
            "longitude": 78.4450648
          },
          "length_meters": 16.82,
          "rating": 0.2509410289,
          "start_node": {
            "latitude": 17.4352548,
            "longitude": 78.4450035
          }
        },
        {
          "end_node": {
            "latitude": 17.4350433,
            "longitude": 78.445099
          },
          "length_meters": 8.79,
          "rating": 0.3089280198,
          "start_node": {
            "latitude": 17.4351153,
            "longitude": 78.4450648
          }
        },
        {
          "end_node": {
            "latitude": 17.4340945,
            "longitude": 78.445759
          },
          "length_meters": 128.23,
          "rating": 0.4003202562,
          "start_node": {
            "latitude": 17.4350433,
            "longitude": 78.445099
          }
        },
        {
          "end_node": {
            "latitude": 17.4342687,
            "longitude": 78.4465126
          },
          "length_meters": 82.34,
          "rating": 0.5934718101,
          "start_node": {
            "latitude": 17.4340945,
            "longitude": 78.445759
          }
        },
        {
          "end_node": {
            "latitude": 17.4344079,
            "longitude": 78.4471224
          },
          "length_meters": 66.52,
          "rating": 0.5934718101,
          "start_node": {
            "latitude": 17.4342687,
            "longitude": 78.4465126
          }
        },
        {
          "end_node": {
            "latitude": 17.4344416,
            "longitude": 78.447229
          },
          "length_meters": 11.91,
          "rating": 0.3522367031,
          "start_node": {
            "latitude": 17.4344079,
            "longitude": 78.4471224
          }
        },
        {
          "end_node": {
            "latitude": 17.4345108,
            "longitude": 78.4480949
          },
          "length_meters": 92.21,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344416,
            "longitude": 78.447229
          }
        },
        {
          "end_node": {
            "latitude": 17.4344298,
            "longitude": 78.4481216
          },
          "length_meters": 9.44,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4345108,
            "longitude": 78.4480949
          }
        },
        {
          "end_node": {
            "latitude": 17.4344473,
            "longitude": 78.4482551
          },
          "length_meters": 14.3,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344298,
            "longitude": 78.4481216
          }
        },
        {
          "end_node": {
            "latitude": 17.4344658,
            "longitude": 78.4483966
          },
          "length_meters": 15.15,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344473,
            "longitude": 78.4482551
          }
        },
        {
          "end_node": {
            "latitude": 17.4346407,
            "longitude": 78.449555
          },
          "length_meters": 124.57,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344658,
            "longitude": 78.4483966
          }
        },
        {
          "end_node": {
            "latitude": 17.4348299,
            "longitude": 78.4502471
          },
          "length_meters": 76.44,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4346407,
            "longitude": 78.449555
          }
        },
        {
          "end_node": {
            "latitude": 17.434855,
            "longitude": 78.450383
          },
          "length_meters": 14.68,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4348299,
            "longitude": 78.4502471
          }
        },
        {
          "end_node": {
            "latitude": 17.435016,
            "longitude": 78.4513177
          },
          "length_meters": 100.78,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.434855,
            "longitude": 78.450383
          }
        }
      ],
      "path_number": 1,
      "total_length_meters": 378.86,
      "total_rating": 0.44
    },
    {
      "algorithm": "OSMnx k-shortest paths",
      "edges": [
        {
          "end_node": {
            "latitude": 17.4353799,
            "longitude": 78.4449259
          },
          "length_meters": 48.09,
          "rating": 0.2740627055,
          "start_node": {
            "latitude": 17.4357507,
            "longitude": 78.4446926
          }
        },
        {
          "end_node": {
            "latitude": 17.4352548,
            "longitude": 78.4450035
          },
          "length_meters": 16.16,
          "rating": 0.2509410289,
          "start_node": {
            "latitude": 17.4353799,
            "longitude": 78.4449259
          }
        },
        {
          "end_node": {
            "latitude": 17.4351153,
            "longitude": 78.4450648
          },
          "length_meters": 16.82,
          "rating": 0.2509410289,
          "start_node": {
            "latitude": 17.4352548,
            "longitude": 78.4450035
          }
        },
        {
          "end_node": {
            "latitude": 17.4350433,
            "longitude": 78.445099
          },
          "length_meters": 8.79,
          "rating": 0.3089280198,
          "start_node": {
            "latitude": 17.4351153,
            "longitude": 78.4450648
          }
        },
        {
          "end_node": {
            "latitude": 17.4340945,
            "longitude": 78.445759
          },
          "length_meters": 128.23,
          "rating": 0.4003202562,
          "start_node": {
            "latitude": 17.4350433,
            "longitude": 78.445099
          }
        },
        {
          "end_node": {
            "latitude": 17.433788,
            "longitude": 78.4460263
          },
          "length_meters": 44.34,
          "rating": 0.4003202562,
          "start_node": {
            "latitude": 17.4340945,
            "longitude": 78.445759
          }
        },
        {
          "end_node": {
            "latitude": 17.4342018,
            "longitude": 78.4466207
          },
          "length_meters": 83.91,
          "rating": 0.3522367031,
          "start_node": {
            "latitude": 17.433788,
            "longitude": 78.4460263
          }
        },
        {
          "end_node": {
            "latitude": 17.4343952,
            "longitude": 78.4476827
          },
          "length_meters": 116.13,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4342018,
            "longitude": 78.4466207
          }
        },
        {
          "end_node": {
            "latitude": 17.434424,
            "longitude": 78.4480776
          },
          "length_meters": 42.11,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4343952,
            "longitude": 78.4476827
          }
        },
        {
          "end_node": {
            "latitude": 17.4344298,
            "longitude": 78.4481216
          },
          "length_meters": 4.71,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.434424,
            "longitude": 78.4480776
          }
        },
        {
          "end_node": {
            "latitude": 17.4344473,
            "longitude": 78.4482551
          },
          "length_meters": 14.3,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344298,
            "longitude": 78.4481216
          }
        },
        {
          "end_node": {
            "latitude": 17.4344658,
            "longitude": 78.4483966
          },
          "length_meters": 15.15,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344473,
            "longitude": 78.4482551
          }
        },
        {
          "end_node": {
            "latitude": 17.4346407,
            "longitude": 78.449555
          },
          "length_meters": 124.57,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344658,
            "longitude": 78.4483966
          }
        },
        {
          "end_node": {
            "latitude": 17.4348299,
            "longitude": 78.4502471
          },
          "length_meters": 76.44,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4346407,
            "longitude": 78.449555
          }
        },
        {
          "end_node": {
            "latitude": 17.434855,
            "longitude": 78.450383
          },
          "length_meters": 14.68,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4348299,
            "longitude": 78.4502471
          }
        },
        {
          "end_node": {
            "latitude": 17.435016,
            "longitude": 78.4513177
          },
          "length_meters": 100.78,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.434855,
            "longitude": 78.450383
          }
        }
      ],
      "path_number": 13,
      "total_length_meters": 346.34,
      "total_rating": 0.35
    },
    {
      "algorithm": "OSMnx k-shortest paths",
      "edges": [
        {
          "end_node": {
            "latitude": 17.4353799,
            "longitude": 78.4449259
          },
          "length_meters": 48.09,
          "rating": 0.2740627055,
          "start_node": {
            "latitude": 17.4357507,
            "longitude": 78.4446926
          }
        },
        {
          "end_node": {
            "latitude": 17.4352548,
            "longitude": 78.4450035
          },
          "length_meters": 16.16,
          "rating": 0.2509410289,
          "start_node": {
            "latitude": 17.4353799,
            "longitude": 78.4449259
          }
        },
        {
          "end_node": {
            "latitude": 17.4351153,
            "longitude": 78.4450648
          },
          "length_meters": 16.82,
          "rating": 0.2509410289,
          "start_node": {
            "latitude": 17.4352548,
            "longitude": 78.4450035
          }
        },
        {
          "end_node": {
            "latitude": 17.4350433,
            "longitude": 78.445099
          },
          "length_meters": 8.79,
          "rating": 0.3089280198,
          "start_node": {
            "latitude": 17.4351153,
            "longitude": 78.4450648
          }
        },
        {
          "end_node": {
            "latitude": 17.4340945,
            "longitude": 78.445759
          },
          "length_meters": 128.23,
          "rating": 0.4003202562,
          "start_node": {
            "latitude": 17.4350433,
            "longitude": 78.445099
          }
        },
        {
          "end_node": {
            "latitude": 17.4342687,
            "longitude": 78.4465126
          },
          "length_meters": 82.34,
          "rating": 0.5934718101,
          "start_node": {
            "latitude": 17.4340945,
            "longitude": 78.445759
          }
        },
        {
          "end_node": {
            "latitude": 17.4344079,
            "longitude": 78.4471224
          },
          "length_meters": 66.52,
          "rating": 0.5934718101,
          "start_node": {
            "latitude": 17.4342687,
            "longitude": 78.4465126
          }
        },
        {
          "end_node": {
            "latitude": 17.4344416,
            "longitude": 78.447229
          },
          "length_meters": 11.91,
          "rating": 0.3522367031,
          "start_node": {
            "latitude": 17.4344079,
            "longitude": 78.4471224
          }
        },
        {
          "end_node": {
            "latitude": 17.4345108,
            "longitude": 78.4480949
          },
          "length_meters": 92.21,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344416,
            "longitude": 78.447229
          }
        },
        {
          "end_node": {
            "latitude": 17.4344298,
            "longitude": 78.4481216
          },
          "length_meters": 9.44,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4345108,
            "longitude": 78.4480949
          }
        },
        {
          "end_node": {
            "latitude": 17.4344473,
            "longitude": 78.4482551
          },
          "length_meters": 14.3,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344298,
            "longitude": 78.4481216
          }
        },
        {
          "end_node": {
            "latitude": 17.4344658,
            "longitude": 78.4483966
          },
          "length_meters": 15.15,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344473,
            "longitude": 78.4482551
          }
        },
        {
          "end_node": {
            "latitude": 17.4346407,
            "longitude": 78.449555
          },
          "length_meters": 124.57,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344658,
            "longitude": 78.4483966
          }
        },
        {
          "end_node": {
            "latitude": 17.4348299,
            "longitude": 78.4502471
          },
          "length_meters": 76.44,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4346407,
            "longitude": 78.449555
          }
        },
        {
          "end_node": {
            "latitude": 17.434855,
            "longitude": 78.450383
          },
          "length_meters": 14.68,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4348299,
            "longitude": 78.4502471
          }
        },
        {
          "end_node": {
            "latitude": 17.435016,
            "longitude": 78.4513177
          },
          "length_meters": 100.78,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.434855,
            "longitude": 78.450383
          }
        }
      ],
      "path_number": 1,
      "total_length_meters": 378.86,
      "total_rating": 0.44
    },
    {
      "algorithm": "OSMnx k-shortest paths",
      "edges": [
        {
          "end_node": {
            "latitude": 17.4353799,
            "longitude": 78.4449259
          },
          "length_meters": 48.09,
          "rating": 0.2740627055,
          "start_node": {
            "latitude": 17.4357507,
            "longitude": 78.4446926
          }
        },
        {
          "end_node": {
            "latitude": 17.4352548,
            "longitude": 78.4450035
          },
          "length_meters": 16.16,
          "rating": 0.2509410289,
          "start_node": {
            "latitude": 17.4353799,
            "longitude": 78.4449259
          }
        },
        {
          "end_node": {
            "latitude": 17.4351153,
            "longitude": 78.4450648
          },
          "length_meters": 16.82,
          "rating": 0.2509410289,
          "start_node": {
            "latitude": 17.4352548,
            "longitude": 78.4450035
          }
        },
        {
          "end_node": {
            "latitude": 17.4350433,
            "longitude": 78.445099
          },
          "length_meters": 8.79,
          "rating": 0.3089280198,
          "start_node": {
            "latitude": 17.4351153,
            "longitude": 78.4450648
          }
        },
        {
          "end_node": {
            "latitude": 17.4340945,
            "longitude": 78.445759
          },
          "length_meters": 128.23,
          "rating": 0.4003202562,
          "start_node": {
            "latitude": 17.4350433,
            "longitude": 78.445099
          }
        },
        {
          "end_node": {
            "latitude": 17.433788,
            "longitude": 78.4460263
          },
          "length_meters": 44.34,
          "rating": 0.4003202562,
          "start_node": {
            "latitude": 17.4340945,
            "longitude": 78.445759
          }
        },
        {
          "end_node": {
            "latitude": 17.4342018,
            "longitude": 78.4466207
          },
          "length_meters": 83.91,
          "rating": 0.3522367031,
          "start_node": {
            "latitude": 17.433788,
            "longitude": 78.4460263
          }
        },
        {
          "end_node": {
            "latitude": 17.4343952,
            "longitude": 78.4476827
          },
          "length_meters": 116.13,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4342018,
            "longitude": 78.4466207
          }
        },
        {
          "end_node": {
            "latitude": 17.434424,
            "longitude": 78.4480776
          },
          "length_meters": 42.11,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4343952,
            "longitude": 78.4476827
          }
        },
        {
          "end_node": {
            "latitude": 17.4344298,
            "longitude": 78.4481216
          },
          "length_meters": 4.71,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.434424,
            "longitude": 78.4480776
          }
        },
        {
          "end_node": {
            "latitude": 17.4344473,
            "longitude": 78.4482551
          },
          "length_meters": 14.3,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344298,
            "longitude": 78.4481216
          }
        },
        {
          "end_node": {
            "latitude": 17.4344658,
            "longitude": 78.4483966
          },
          "length_meters": 15.15,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344473,
            "longitude": 78.4482551
          }
        },
        {
          "end_node": {
            "latitude": 17.4346407,
            "longitude": 78.449555
          },
          "length_meters": 124.57,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344658,
            "longitude": 78.4483966
          }
        },
        {
          "end_node": {
            "latitude": 17.4348299,
            "longitude": 78.4502471
          },
          "length_meters": 76.44,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4346407,
            "longitude": 78.449555
          }
        },
        {
          "end_node": {
            "latitude": 17.434855,
            "longitude": 78.450383
          },
          "length_meters": 14.68,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4348299,
            "longitude": 78.4502471
          }
        },
        {
          "end_node": {
            "latitude": 17.435016,
            "longitude": 78.4513177
          },
          "length_meters": 100.78,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.434855,
            "longitude": 78.450383
          }
        }
      ],
      "path_number": 13,
      "total_length_meters": 346.34,
      "total_rating": 0.35
    },
    {
      "algorithm": "OSMnx k-shortest paths",
      "edges": [
        {
          "end_node": {
            "latitude": 17.4353799,
            "longitude": 78.4449259
          },
          "length_meters": 48.09,
          "rating": 0.2740627055,
          "start_node": {
            "latitude": 17.4357507,
            "longitude": 78.4446926
          }
        },
        {
          "end_node": {
            "latitude": 17.4352548,
            "longitude": 78.4450035
          },
          "length_meters": 16.16,
          "rating": 0.2509410289,
          "start_node": {
            "latitude": 17.4353799,
            "longitude": 78.4449259
          }
        },
        {
          "end_node": {
            "latitude": 17.4351153,
            "longitude": 78.4450648
          },
          "length_meters": 16.82,
          "rating": 0.2509410289,
          "start_node": {
            "latitude": 17.4352548,
            "longitude": 78.4450035
          }
        },
        {
          "end_node": {
            "latitude": 17.4350433,
            "longitude": 78.445099
          },
          "length_meters": 8.79,
          "rating": 0.3089280198,
          "start_node": {
            "latitude": 17.4351153,
            "longitude": 78.4450648
          }
        },
        {
          "end_node": {
            "latitude": 17.4352313,
            "longitude": 78.4457879
          },
          "length_meters": 76.01,
          "rating": 0.3006614552,
          "start_node": {
            "latitude": 17.4350433,
            "longitude": 78.445099
          }
        },
        {
          "end_node": {
            "latitude": 17.4353464,
            "longitude": 78.4462711
          },
          "length_meters": 52.83,
          "rating": 0.2740476843,
          "start_node": {
            "latitude": 17.4352313,
            "longitude": 78.4457879
          }
        },
        {
          "end_node": {
            "latitude": 17.4353689,
            "longitude": 78.4463748
          },
          "length_meters": 11.28,
          "rating": 0.3006614552,
          "start_node": {
            "latitude": 17.4353464,
            "longitude": 78.4462711
          }
        },
        {
          "end_node": {
            "latitude": 17.4349517,
            "longitude": 78.4464208
          },
          "length_meters": 46.65,
          "rating": 0.2992936669,
          "start_node": {
            "latitude": 17.4353689,
            "longitude": 78.4463748
          }
        },
        {
          "end_node": {
            "latitude": 17.4349469,
            "longitude": 78.4466779
          },
          "length_meters": 27.28,
          "rating": 0.38925652,
          "start_node": {
            "latitude": 17.4349517,
            "longitude": 78.4464208
          }
        },
        {
          "end_node": {
            "latitude": 17.4349426,
            "longitude": 78.4469115
          },
          "length_meters": 24.79,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4349469,
            "longitude": 78.4466779
          }
        },
        {
          "end_node": {
            "latitude": 17.4349392,
            "longitude": 78.447095
          },
          "length_meters": 19.47,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4349426,
            "longitude": 78.4469115
          }
        },
        {
          "end_node": {
            "latitude": 17.4344079,
            "longitude": 78.4471224
          },
          "length_meters": 59.15,
          "rating": 0.38925652,
          "start_node": {
            "latitude": 17.4349392,
            "longitude": 78.447095
          }
        },
        {
          "end_node": {
            "latitude": 17.4344416,
            "longitude": 78.447229
          },
          "length_meters": 11.91,
          "rating": 0.3522367031,
          "start_node": {
            "latitude": 17.4344079,
            "longitude": 78.4471224
          }
        },
        {
          "end_node": {
            "latitude": 17.4345108,
            "longitude": 78.4480949
          },
          "length_meters": 92.21,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344416,
            "longitude": 78.447229
          }
        },
        {
          "end_node": {
            "latitude": 17.4344298,
            "longitude": 78.4481216
          },
          "length_meters": 9.44,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4345108,
            "longitude": 78.4480949
          }
        },
        {
          "end_node": {
            "latitude": 17.4344473,
            "longitude": 78.4482551
          },
          "length_meters": 14.3,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344298,
            "longitude": 78.4481216
          }
        },
        {
          "end_node": {
            "latitude": 17.4344658,
            "longitude": 78.4483966
          },
          "length_meters": 15.15,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344473,
            "longitude": 78.4482551
          }
        },
        {
          "end_node": {
            "latitude": 17.4346407,
            "longitude": 78.449555
          },
          "length_meters": 124.57,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4344658,
            "longitude": 78.4483966
          }
        },
        {
          "end_node": {
            "latitude": 17.4348299,
            "longitude": 78.4502471
          },
          "length_meters": 76.44,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4346407,
            "longitude": 78.449555
          }
        },
        {
          "end_node": {
            "latitude": 17.434855,
            "longitude": 78.450383
          },
          "length_meters": 14.68,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.4348299,
            "longitude": 78.4502471
          }
        },
        {
          "end_node": {
            "latitude": 17.435016,
            "longitude": 78.4513177
          },
          "length_meters": 100.78,
          "rating": 0.0,
          "start_node": {
            "latitude": 17.434855,
            "longitude": 78.450383
          }
        }
      ],
      "path_number": 14,
      "total_length_meters": 374.98,
      "total_rating": 0.31
    }
  ]
}






# Function to check if two paths are similar
def is_similar_path(path1, path2, distance_threshold=60, rating_threshold=1.0):
    """
    Check if two paths are similar based on:
    1. The total distance of differing edges (must be less than `distance_threshold` meters).
    2. The total rating of differing edges (must be less than `rating_threshold`).

    Parameters:
        path1 (dict): First path with 'edges' as a list of dictionaries.
        path2 (dict): Second path with 'edges' as a list of dictionaries.
        distance_threshold (float): Maximum allowed total distance of differing edges (in meters).
        rating_threshold (float): Maximum allowed total rating of differing edges.

    Returns:
        bool: True if both conditions are met, False otherwise.
    """
    # Extract the edges from both paths
    edges1 = path1['edges']
    edges2 = path2['edges']

    # Convert edges to sets of tuples for comparison
    set_edges1 = {(edge['start_node']['latitude'], edge['start_node']['longitude'],
                   edge['end_node']['latitude'], edge['end_node']['longitude']) for edge in edges1}
    set_edges2 = {(edge['start_node']['latitude'], edge['start_node']['longitude'],
                   edge['end_node']['latitude'], edge['end_node']['longitude']) for edge in edges2}

    # Find the symmetric difference (edges present in one path but not the other)
    edge_difference = set_edges1.symmetric_difference(set_edges2)

    print(f"Path 1 Edges: {set_edges1}")
    print(f"Path 2 Edges: {set_edges2}")
    print(f"Differing Edges: {edge_difference}")
    print(f"Number of Differing Edges: {len(edge_difference)}")

    # Calculate the total distance and total rating of the differing edges
    total_distance = 0
    total_rating = 0

    # Extract ratings and distances for differing edges
    for edge in edge_difference:
        # Find the corresponding edge in the original paths to get its length and rating
        for path in [path1, path2]:
            for e in path['edges']:
                if ((e['start_node']['latitude'], e['start_node']['longitude'],
                     e['end_node']['latitude'], e['end_node']['longitude']) == edge or
                    (e['end_node']['latitude'], e['end_node']['longitude'],
                     e['start_node']['latitude'], e['start_node']['longitude']) == edge):
                    # Calculate distance using great_circle
                    coord1 = (e['start_node']['latitude'], e['start_node']['longitude'])
                    coord2 = (e['end_node']['latitude'], e['end_node']['longitude'])
                    edge_length = great_circle(coord1, coord2).meters
                    total_distance += edge_length

                    # Add the rating of the edge
                    total_rating += e['rating']

                    print(f"Edge {edge} has a distance of {edge_length:.2f} meters and a rating of {e['rating']:.2f}.")
                    break

    # Print summary of calculations
    print(f"Total Distance of Differing Edges: {total_distance:.2f} meters")
    print(f"Total Rating of Differing Edges: {total_rating:.2f}")

    # Check if both conditions are satisfied
    return total_distance < distance_threshold and total_rating < rating_threshold


# Get the starting point for centering the map
start_location = (data["paths"][0]["edges"][0]["start_node"]["latitude"],
                  data["paths"][0]["edges"][0]["start_node"]["longitude"])
m = folium.Map(location=start_location, zoom_start=18)

# Define colors for different paths
colors = ["blue", "red", "green", "purple", "orange"]

# Plot each path
for i, path in enumerate(data["paths"]):
    color = colors[i % len(colors)]  # Rotate colors if more than the list size
    for edge in path["edges"]:
        start_node = (edge["start_node"]["latitude"], edge["start_node"]["longitude"])
        end_node = (edge["end_node"]["latitude"], edge["end_node"]["longitude"])
        folium.PolyLine([start_node, end_node], color=color, weight=5, opacity=0.7).add_to(m)

# Save the map to an HTML file and display it
map_filename = "osm_paths.html"
m.save(map_filename)
print(f"Map saved as {map_filename}. Open this file in a browser to view.")