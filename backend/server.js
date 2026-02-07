const express = require("express");
const multer = require("multer");
const axios = require("axios");
const cors = require("cors");
const FormData = require("form-data");

const app = express();
app.use(cors());

const upload = multer({ storage: multer.memoryStorage() });

app.post("/analyze", upload.single("resume"), async (req, res) => {
  try {
    const formData = new FormData();
    formData.append("resume", req.file.buffer, req.file.originalname);
    formData.append("job_desc", req.body.job_desc);

    const response = await axios.post(
      "http://127.0.0.1:5001/analyze",
      formData,
      {
        headers: {
          ...formData.getHeaders()
        }
      }
    );

    res.json(response.data);
  } catch (error) {
    console.error(error.message);
    res.status(500).json({ error: "AI service error" });
  }
});

app.listen(5000, () => {
  console.log("Backend running on http://localhost:5000");
});
