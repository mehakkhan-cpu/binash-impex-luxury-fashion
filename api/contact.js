module.exports = async function handler(req, res) {
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return res.status(405).json({ success: false, message: 'Method not allowed.' });
  }

  const accessKey = process.env.WEB3FORMS_ACCESS_KEY;
  if (!accessKey) {
    return res.status(500).json({
      success: false,
      message: 'Contact form submission is not configured. Please try again later.'
    });
  }

  if (!req.body || typeof req.body !== 'object' || Array.isArray(req.body)) {
    return res.status(400).json({ success: false, message: 'Invalid contact form submission.' });
  }

  try {
    const response = await fetch('https://api.web3forms.com/submit', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'User-Agent': 'BINASH-IMPEX-Contact-Form/1.0'
      },
      body: JSON.stringify({ ...req.body, access_key: accessKey })
    });
    const responseBody = await response.text();
    let result;

    try {
      result = JSON.parse(responseBody);
    } catch (error) {
      console.error('Web3Forms returned an invalid JSON response:', {
        status: response.status,
        responseText: responseBody,
        error
      });
      return res.status(502).json({
        success: false,
        message: 'The contact service returned an invalid response. Please try again later.'
      });
    }

    return res.status(response.status).json(result);
  } catch (error) {
    console.error('Web3Forms request failed:', error);
    return res.status(502).json({
      success: false,
      message: 'Unable to reach the contact service. Please try again later.'
    });
  }
};
