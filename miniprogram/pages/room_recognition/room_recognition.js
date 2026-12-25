const app = getApp();
Page({
  data: { roomType: '', instructions: '' },
  takePhoto() {
    wx.chooseImage({
      count: 1,
      success: (res) => {
        wx.uploadFile({
          url: `${app.globalData.serverUrl}/api/ai/room_recognition`,
          filePath: res.tempFilePaths[0],
          name: 'image',
          success: (resp) => {
            const data = JSON.parse(resp.data);
            this.setData({ roomType: data.room_type, instructions: data.instructions });
          }
        });
      }
    });
  }
});