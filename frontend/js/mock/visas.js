/*
 * MOCK DATA — VIRTUAL / FICTIONAL
 * 演示用虚构签证数据源。所有记录均为虚构，不含任何真实姓名、护照号或国家。
 * 签证编号格式：TASV-{类型码}-{国家}-{护照后四位}-{两位随机}
 * 类型码 V=Tourist / B=Business / F=Family Visit / W=Work / S=Student / R=Permanent Residence。
 */
(function () {
  'use strict';

  var RECORDS = [
    {
      visa_number: 'TASV-V-China-0193-42',
      full_name: 'Liorande Vasse',
      passport_no: 'AU-4820193',
      nationality: 'Aurelia',
      visa_type: 'Tourist Visa',
      valid_until: '2026-12-31'
    },
    {
      visa_number: 'TASV-B-USA-0154-78',
      full_name: 'Merrek Tolnay',
      passport_no: 'NV-7730154',
      nationality: 'Norvand',
      visa_type: 'Business Visa',
      valid_until: '2027-03-15'
    },
    {
      visa_number: 'TASV-S-Japan-8721-15',
      full_name: 'Ilse Vandermeer',
      passport_no: 'KL-3308721',
      nationality: 'Kaledon',
      visa_type: 'Student Visa',
      valid_until: '2027-08-31'
    },
    {
      visa_number: 'TASV-W-Germany-1208-63',
      full_name: 'Orsaline Duquet',
      passport_no: 'VP-5561208',
      nationality: 'Vesperia',
      visa_type: 'Work Visa',
      valid_until: '2028-01-31'
    },
    {
      visa_number: 'TASV-F-France-4470-29',
      full_name: 'Halvard Sorenson',
      passport_no: 'SR-9914470',
      nationality: 'Sarmatia',
      visa_type: 'Family Visit Visa',
      valid_until: '2026-11-30'
    }
  ];

  window.MOCK_VISAS = {
    all: RECORDS,

    find: function (visaNumber) {
      if (typeof visaNumber !== 'string') return null;

      var query = visaNumber.trim().toUpperCase();
      if (!query) return null;

      for (var i = 0; i < RECORDS.length; i++) {
        if (RECORDS[i].visa_number.toUpperCase() === query) {
          return RECORDS[i];
        }
      }
      return null;
    }
  };
})();
